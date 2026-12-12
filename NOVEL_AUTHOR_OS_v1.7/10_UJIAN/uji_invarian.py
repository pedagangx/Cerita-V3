#!/usr/bin/env python3
"""Ujian invarian enjin (A5.1 / S1 / G22).

Setiap invarian ialah sifat yang MESTI sentiasa benar. Kegagalan bermakna
repositori sudah rosak, bukan sekadar gaya.

Lulus apabila: `python 10_UJIAN/uji_invarian.py` keluar 0 dengan 12/12.
Kod keluar 1 jika mana-mana invarian gagal; senarai pelanggaran dicetak.
"""
from __future__ import annotations

import glob
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import yaml

E = Path(__file__).resolve().parents[1]
LEJAR = E / '01_PROJEK' / 'KEPUTUSAN_PENGARANG.yaml'
ARKIB = E / '09_REKOD' / 'SEJARAH' / 'KEPUTUSAN_PENGARANG_SEJARAH.yaml'
DAFTAR = E / '00_KAWALAN' / 'DAFTAR_FAIL.yaml'
MANIFEST = E / 'MANIFEST_SHA256.json'
SKEMA_MANIFEST = E / '00_KAWALAN' / 'SKEMA_MANIFEST_SHA256.yaml'
ANCHOR = date(1996, 4, 28)
ZON = ('00_DRAF_BELUM_DILULUSKAN', '10_DALAM_SEMAKAN', '20_DILULUSKAN_DAN_DIKUNCI')

gagal: list[str] = []


def rekod(invarian: str, ok: bool, butir: str = '') -> None:
    print(('LULUS' if ok else 'GAGAL'), '|', invarian, ('| ' + butir) if butir else '')
    if not ok:
        gagal.append(f'{invarian}: {butir}')


def i1_lejar_tidak_menurun() -> None:
    """Bilangan entri lejar aktif + arkib tidak kurang daripada 150."""
    a = len((yaml.safe_load(LEJAR.read_text(encoding='utf-8')) or {}).get('keputusan') or [])
    b = len((yaml.safe_load(ARKIB.read_text(encoding='utf-8')) or {}).get('keputusan') or [])
    rekod('1 lejar tidak menurun', a + b >= 150, f'aktif {a} + arkib {b} = {a + b} (min 150)')


def i2_daftar_wujud() -> None:
    """Setiap laluan dalam DAFTAR_FAIL wujud pada cakera."""
    d = yaml.safe_load(DAFTAR.read_text(encoding='utf-8')) or {}
    hilang = [x['laluan_fail'] for x in d.get('senarai_fail') or []
              if not (E / x['laluan_fail']).exists()]
    rekod('2 daftar menunjuk fail wujud', not hilang, f'{len(hilang)} hilang: {hilang[:3]}')


def i3_skema_manifest_beku() -> None:
    """Skema manifest wujud dan manifest mematuhinya."""
    if not SKEMA_MANIFEST.exists():
        rekod('3 skema manifest beku', False, 'SKEMA_MANIFEST_SHA256.yaml tiada')
        return
    s = yaml.safe_load(SKEMA_MANIFEST.read_text(encoding='utf-8')) or {}
    m = yaml.safe_load(MANIFEST.read_text(encoding='utf-8')) or {}
    wajib = set(s.get('kunci_wajib') or [])
    rekod('3 skema manifest beku', wajib <= set(m), f'kunci hilang: {sorted(wajib - set(m))}')


def i4_alat_ada_pemanggil() -> None:
    """Setiap modul dalam 11_ALAT dipanggil oleh fail lain."""
    semua = ''.join(p.read_text(encoding='utf-8', errors='ignore')
                    for p in list(E.glob('11_ALAT/*.py')) + [E / 'sistem_pengarang.py'])
    yatim = [p.stem for p in E.glob('11_ALAT/*.py')
             if p.stem not in ('__init__',) and f'{p.stem}' not in semua.replace(p.stem, '', 1)]
    # laluan lebih tepat: cari nama modul dalam fail selain dirinya
    yatim = []
    for p in E.glob('11_ALAT/*.py'):
        if p.stem == '__init__':
            continue
        dirujuk = False
        for q in list(E.glob('11_ALAT/*.py')) + [E / 'sistem_pengarang.py']:
            if q == p:
                continue
            if p.stem in q.read_text(encoding='utf-8', errors='ignore'):
                dirujuk = True
                break
        if not dirujuk:
            yatim.append(p.stem)
    rekod('4 setiap alat ada pemanggil', not yatim, f'yatim: {yatim}')


def i5_zon_ada_penunjuk() -> None:
    """Setiap zon artifak mempunyai BACA_DAHULU.md."""
    hilang = [z for z in ZON if not (E / '07_ARTIFAK' / z / 'BACA_DAHULU.md').exists()]
    rekod('5 zon artifak ada penunjuk', not hilang, f'tiada: {hilang}')


def i6_rujuk_watak_sah() -> None:
    """Setiap WATAK-XXX yang dipetik wujud dan nombornya padan dengan nama fail."""
    wujud = {re.search(r'WATAK-(\d+)', p.name).group(1) for p in E.glob('02_KANON/PANDUAN_WATAK/WATAK-*.yaml')}
    salah = []
    for p in list(E.glob('02_KANON/**/*.yaml')) + list(E.glob('05_KEADAAN/*.yaml')):
        for i, l in enumerate(p.read_text(encoding='utf-8', errors='ignore').splitlines(), 1):
            for m in re.finditer(r'(?<!DISEMBER-)WATAK-(\d{3})', l):
                if m.group(1) not in wujud and m.group(1) != '000':
                    salah.append(f'{p.name}:{i} WATAK-{m.group(1)}')
    rekod('6 rujukan watak sah', not salah, f'{len(salah)} salah: {salah[:3]}')


def i7_nama_satu_sumber() -> None:
    """nama_penuh mesti sama dalam dosier, induk dan ALIAS."""
    induk = yaml.safe_load((E / '02_KANON/PANDUAN_WATAK.yaml').read_text(encoding='utf-8'))['senarai_watak']
    beza = []
    for p in E.glob('02_KANON/PANDUAN_WATAK/WATAK-*.yaml'):
        d = yaml.safe_load(p.read_text(encoding='utf-8')) or {}
        wid = d.get('id_watak')
        nama = (d.get('watak') or {}).get('nama_penuh')
        if wid in induk and induk[wid].get('nama_penuh') != nama:
            beza.append(f'{wid}: dosier={nama!r} induk={induk[wid].get("nama_penuh")!r}')
    rekod('7 nama satu-sumber', not beza, f'{len(beza)} beza: {beza[:2]}')


def i8_hari_padan() -> None:
    """Setiap tarikh dalam TAKWIM yang menyebut hari mesti padan."""
    p = E / '02_KANON/TAKWIM_KRONOLOGI.yaml'
    salah = []
    hari = ['Isnin', 'Selasa', 'Rabu', 'Khamis', 'Jumaat', 'Sabtu', 'Ahad']
    for ev in (yaml.safe_load(p.read_text(encoding='utf-8')) or {}).get('tetap_peristiwa') or []:
        t = str(ev.get('tarikh', ''))
        m = re.match(r'(\d{4}-\d{2}-\d{2}) \(([A-Za-z]+)\)', t)
        if not m:
            continue
        sebenar = date.fromisoformat(m.group(1)).strftime('%A')
        peta = {'Monday': 'Isnin', 'Tuesday': 'Selasa', 'Wednesday': 'Rabu', 'Thursday': 'Khamis',
                'Friday': 'Jumaat', 'Saturday': 'Sabtu', 'Sunday': 'Ahad'}
        if peta[sebenar] != m.group(2):
            salah.append(f'{m.group(1)} kata {m.group(2)}, sebenarnya {peta[sebenar]}')
    rekod('8 hari tarikh padan', not salah, f'{salah[:2]}')


def i9_tiada_bawah_18() -> None:
    """Watak dengan slot seks mesti genap 18 sebelum adegan intim pertama."""
    salah = []
    for p in E.glob('02_KANON/PANDUAN_WATAK/WATAK-*.yaml'):
        d = (yaml.safe_load(p.read_text(encoding='utf-8')) or {}).get('watak') or {}
        if not (d.get('signature_seks') or d.get('psikologi_intim')):
            continue
        lahir = d.get('kelahiran_tarikh')
        if not lahir:
            continue
        y = int(str(lahir)[:4])
        m = int(str(lahir)[5:7])
        umur = ANCHOR.year - y - ((ANCHOR.month, ANCHOR.day) < (m, int(str(lahir)[8:10])))
        if umur < 18:
            teks = yaml.safe_dump(d, allow_unicode=True)
            if 'OFF' not in teks.upper():
                salah.append(f'{p.name} umur {umur}, tiada penanda OFF')
    rekod('9 tiada slot seks bawah 18', not salah, f'{salah[:3]}')


def i10_anchor_konsisten() -> None:
    """JAM_INDUK dan ASAS_KEADAAN mesti pada anchor 28 April 1996."""
    j = yaml.safe_load((E / '05_KEADAAN/JAM_INDUK.yaml').read_text(encoding='utf-8')) or {}
    a = yaml.safe_load((E / '05_KEADAAN/ASAS_KEADAAN.yaml').read_text(encoding='utf-8')) or {}
    ok = str(j.get('kanonik_datetime', '')).startswith('1996-04-28') and str(a.get('masa_disahkan', '')).startswith('1996-04-28')
    rekod('10 anchor 28 April konsisten', ok, f"jam={j.get('kanonik_datetime')} asas={a.get('masa_disahkan')}")


def i11_tiada_marker_terbuka() -> None:
    """Tiada penanda ⧗ dalam fail kanun."""
    salah = [p.name for p in list(E.glob('02_KANON/**/*.yaml')) + list(E.glob('02_KANON/**/*.md'))
             if '⧗' in p.read_text(encoding='utf-8', errors='ignore')]
    rekod('11 tiada penanda terbuka', not salah, f'{salah[:3]}')


def i12_aras_panas() -> None:
    """Setiap aras_panas adegan <= janji panas novel."""
    janji_p = E / '01_PROJEK/KONTRAK_NARATIF.yaml'
    janji = (yaml.safe_load(janji_p.read_text(encoding='utf-8')) or {}).get('janji_panas')
    if janji is None:
        rekod('12 aras panas <= janji', False, 'KONTRAK_NARATIF.janji_panas tiada')
        return
    lebih = []
    for p in E.glob('02_KANON/**/*.yaml'):
        for i, l in enumerate(p.read_text(encoding='utf-8', errors='ignore').splitlines(), 1):
            m = re.search(r'aras_panas:\s*(\d+)', l)
            if m and int(m.group(1)) > int(janji):
                lebih.append(f'{p.name}:{i}={m.group(1)}')
    rekod('12 aras panas <= janji', not lebih, f'{lebih[:3]}')


def i13_prop_patuh_skema() -> None:
    """Setiap LOK mesti ada prop.ada sebagai senarai dict {nama, ruang}."""
    rosak = []
    for f in glob.glob(str(E / '02_KANON' / 'PANDUAN_LOKASI' / '**' / 'LOK-*.yaml'), recursive=True):
        L = (yaml.safe_load(open(f, encoding='utf-8')) or {}).get('lokasi') or {}
        pr = L.get('prop')
        if not isinstance(pr, dict) or not isinstance(pr.get('ada'), list):
            rosak.append(os.path.basename(f))
            continue
        for x in pr['ada']:
            if not isinstance(x, dict) or 'nama' not in x or 'ruang' not in x:
                rosak.append(os.path.basename(f))
                break
    rekod('13 prop patuh skema', not rosak, str(rosak))


def i14_kitar_haid() -> None:
    """Setiap wanita subur aktif yang ada peraturan_seks mesti ada kitar_haid sah."""
    KANAK = {'011', '012', '041'}
    SUBUR = []
    for g0 in glob.glob(str(E / '02_KANON' / 'PANDUAN_WATAK' / 'WATAK-*.yaml')):
        w0 = (yaml.safe_load(open(g0, encoding='utf-8')) or {}).get('watak') or {}
        n0 = os.path.basename(g0)[6:9]
        if w0.get('jantina') == 'perempuan' and n0 not in KANAK:
            SUBUR.append(n0)
    rosak = []
    for n in SUBUR:
        g = glob.glob(str(E / '02_KANON' / 'PANDUAN_WATAK' / f'WATAK-{n}_*.yaml'))
        if not g:
            rosak.append(f'{n}: dosier tiada')
            continue
        w = (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}
        k = w.get('kitar_haid')
        if not isinstance(k, dict) or not k.get('status'):
            rosak.append(f'{n}: kitar_haid tiada')
            continue
        if 'MENOPAUS' in str(k.get('status')):
            continue
        for m in ('kala_terakhir_mula', 'kala_panjang', 'kitar'):
            if not k.get(m):
                rosak.append(f'{n}: {m} kosong')
    rekod('14 kitar haid lengkap', not rosak, str(rosak))


def utama() -> int:
    for f in (i1_lejar_tidak_menurun, i2_daftar_wujud, i3_skema_manifest_beku,
              i4_alat_ada_pemanggil, i5_zon_ada_penunjuk, i6_rujuk_watak_sah,
              i7_nama_satu_sumber, i8_hari_padan, i9_tiada_bawah_18,
              i10_anchor_konsisten, i11_tiada_marker_terbuka, i12_aras_panas,
              i13_prop_patuh_skema, i14_kitar_haid):
        f()
    print(f'\n{14 - len(gagal)}/14 lulus')
    return 0 if not gagal else 1


if __name__ == '__main__':
    sys.exit(utama())
