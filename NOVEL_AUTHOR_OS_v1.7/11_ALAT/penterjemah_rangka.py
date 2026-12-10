#!/usr/bin/env python3
"""Terjemah rangka pengarang kepada tugas beridentiti, masa adegan dan pilihan fail tepat.
Skop v1.6: cadangan, plot ringkas, plot terperinci, kontrak adegan dan prosa.
Gunakan ID petikan bagi rujukan tambahan. Maklumat yang tidak difahami ditolak.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml

from asas_pelaksanaan import AKAR, baca_yaml, KegagalanPelaksanaan
from memori_naratif import masa_iso
from kontrak_v16 import wajib

LALUAN_SKOP = {
    'intim':'LALUAN-KEINTIMAN-ADEGAN',
    'cadangan': 'LALUAN-CADANGAN',
    'adegan': 'LALUAN-ADEGAN-RANCANGAN',
    'plot': 'LALUAN-PLOT-RINGKAS',
    'plot-ringkas': 'LALUAN-PLOT-RINGKAS',
    'plot-terperinci': 'LALUAN-PLOT-TERPERINCI',
    'prosa': 'LALUAN-ADEGAN-PROSA',
}
PENCETUS_SKOP = {
    'LALUAN-CADANGAN': '/cadangan',
    'LALUAN-ADEGAN-RANCANGAN': '/adegan.rancangan',
    'LALUAN-PLOT-RINGKAS': '/plot.ringkas',
    'LALUAN-PLOT-TERPERINCI': '/plot.butiran',
    'LALUAN-ADEGAN-PROSA': '/adegan.prosa',
    'LALUAN-KEINTIMAN-ADEGAN': '/adegan.keintiman',
}
# Bendera dibuka melalui 'fokus' dalam bahasa manusia, bukan nama bendera. Setiap satu
# menarik fail kraf berbeza, dan setiap satu menambah berat kepada pakej. Mengaktifkan
# semuanya memenuhi siling 120,000 aksara dan menggugurkan fail TERAS — jadi penterjemah
# hanya membuka apa yang diminta. Ukur dahulu, jangan teka.
FOKUS_KE_BENDERA = {'dialog':['dialog_hadir'],'bahasa':['bahasa_ms'],'watak':['watak_diperlukan'],'lokasi':['lokasi_diperlukan']}

MEDAN_WATAK = ['nama_penuh','kelahiran_tarikh','nama_panggilan','panggilan','suara_penanda','profil_dialek','status_hubungan','peranan']
MEDAN_LOKASI = ['nama_lokasi', 'penerangan_fizikal', 'ciri_sensori', 'pintu_keluar',
                'ruang_bersebelahan', 'akses', 'risiko']
KATA_UMUM = {'rumah', 'bilik', 'felda', 'jitra', 'london', 'jalan', 'kawasan', 'bandar', 'dan'}


def _token(teks: str) -> set[str]:
    # Apostrof dibuang supaya "#bilikclaris" dalam senarai YAML ('#bilikclaris')
    # bertemu kueri bilikclaris. Ia bukan sebahagian nama.
    bersih = str(teks).casefold().replace("'", '').replace('"', '')
    token = {t for t in re.split(r'[^0-9a-z]+', bersih) if t}
    # Varian tanpa pemisah: "rumah_aminah" dan "rumahaminah" ialah tag yang sama.
    padat = re.sub(r'[^0-9a-z]+', '', bersih)
    if padat:
        token.add(padat)
    return token


def _padan(kueri: str, calon: list[tuple[str, str, Path]]) -> tuple[Path | None, list[str]]:
    """Padankan nama manusia kepada fail kanun. Pulangkan (laluan, senarai calon jika kabur)."""
    q = _token(kueri)
    tepat = [c for c in calon if q and q == _token(c[0])]
    if len(tepat) == 1:
        return tepat[0][2], []
    kena = [c for c in calon if q and q <= _token(c[0]) | _token(c[1])]
    if len(kena) == 1:
        return kena[0][2], []
    # Buang kata umum: 'Rumah Naimah' tidak sepatutnya memadankan setiap rumah di Jitra.
    q_khas = q - KATA_UMUM
    khas = [c for c in kena if q_khas and q_khas <= _token(c[0]) | _token(c[1])]
    if len(khas) == 1:
        return khas[0][2], []
    kabur = khas or kena or calon
    return None, [f'{c[0]} — {c[1]}' for c in kabur[:8]]


def indeks_watak() -> list[tuple[str, str, Path]]:
    senarai = []
    for f in sorted((AKAR / '02_KANON/PANDUAN_WATAK').glob('WATAK-*.yaml')):
        d = baca_yaml(f)
        w = d.get('watak') or {}
        nama = str(w.get('nama_penuh') or f.stem)
        alias = ' '.join(str(w.get(k) or '') for k in ('nama_panggilan', 'nama_penuh'))
        senarai.append((nama, alias + ' ' + f.stem, f))
    return senarai


def indeks_lokasi() -> list[tuple[str, str, Path]]:
    senarai = []
    for f in sorted((AKAR / '02_KANON/PANDUAN_LOKASI').glob('*/*.yaml')):
        d = baca_yaml(f)
        lok = d.get('lokasi') or {}
        nama = str(lok.get('nama_lokasi') or f.stem)
        # pencetus ialah tag utama, jadi ia mesti boleh dicari juga.
        alias = ' '.join(str(lok.get(k) or '') for k in ('pencetus', 'nama_lain', 'tajuk', 'zon'))
        senarai.append((nama, alias + ' ' + f.stem, f))
    return senarai


def umur_pada(tarikh_lahir: str, sauh: str | None = None) -> int | None:
    if sauh is None:return None
    from datetime import date
    try:
        lahir=date.fromisoformat(str(tarikh_lahir)[:10]);scene=masa_iso(sauh).date()
        return scene.year-lahir.year-((scene.month,scene.day)<(lahir.month,lahir.day))
    except (ValueError,TypeError,KegagalanPelaksanaan):return None


def pemilih_watak(fail: Path, intim=False) -> dict:
    d = baca_yaml(fail)
    ada = set((d.get('watak') or {}).keys())
    medan = [f'watak.{m}' for m in MEDAN_WATAK if m in ada and (intim or m not in {'fizikal_intim','psikologi_intim','perancangan_intim'})]
    return {'yaml_laluan': medan}


def pemilih_lokasi(fail: Path) -> dict:
    d = baca_yaml(fail)
    ada = set((d.get('lokasi') or {}).keys())
    medan = [f'lokasi.{m}' for m in MEDAN_LOKASI if m in ada]
    return {'yaml_laluan': medan}


def terjemah(rangka: dict) -> tuple[dict, list[str]]:
    nota: list[str] = []
    allowed={'intim','id_posisi','fokus_deria','kelayakan','masa','skop','watak','lokasi','dialog','fokus','bendera_tambahan','id_permintaan','bab','tajuk','pencetus','tujuan','id_adegan','pov','id_cabang','id_snapshot','artifak_rujukan','dasar_penyedia','profil_model','had_keluaran','profil_dialek','id_rujukan','id_bab','urutan_bab','urutan_adegan','id_tugas','id_kontrak_adegan_sumber','kapsul_sebelum_sha256','segmen','rujukan_tambahan','konteks_dalam_permintaan','segmen_sebelum'}
    wajib(type(rangka) is dict and not set(rangka)-allowed,'RANGKA_MEDAN_TIDAK_DIKENALI',set(rangka)-allowed)
    scene_time=masa_iso(rangka.get('masa') or (baca_yaml('05_KEADAAN/JAM_INDUK.yaml').get('kanonik_datetime'))).isoformat()
    ids=[];resolved_names={};ages={}
    skop = str(rangka.get('skop') or 'prosa').strip().casefold()
    id_laluan = LALUAN_SKOP.get(skop)
    if not id_laluan:
        raise SystemExit(f"skop tidak dikenali: {skop!r}. Pilih: {', '.join(sorted(LALUAN_SKOP))}")
    intim = bool(rangka.get('intim')) or id_laluan == 'LALUAN-KEINTIMAN-ADEGAN'
    if id_laluan == 'LALUAN-KEINTIMAN-ADEGAN':
        intim = True

    pemilih: dict[str, dict] = {}
    umur_semua: list[int] = []
    for nama in rangka.get('watak') or []:
        fail, kabur = _padan(nama, indeks_watak())
        if not fail:
            raise SystemExit(f"watak tidak dapat dipastikan: {nama!r}\n  calon: " + '\n  '.join(kabur))
        rel = fail.relative_to(AKAR).as_posix()
        pemilih[rel] = pemilih_watak(fail,intim)
        d = baca_yaml(fail)
        wid=d.get('id_watak') or re.search(r'WATAK-\d+',fail.name).group(0)
        ids.append(wid);resolved_names[nama]=wid
        umur = umur_pada((d.get('watak') or {}).get('kelahiran_tarikh'),scene_time)
        ages[wid]=umur
        if umur is not None:
            umur_semua.append(umur)
        nota.append(f'watak {nama!r} -> {rel} (umur {umur})')
        if umur is not None and umur < 18:
            nota.append(f'  AMARAN: {nama} berumur {umur} — adegan intim tidak dibenarkan.')

    if intim:
        wajib(len(umur_semua)>=2 and len(umur_semua)==len(ids) and min(umur_semua)>=18,'UMUR_PESERTA_TIDAK_LAYAK',umur_semua)
    lokasi = rangka.get('lokasi')
    if lokasi:
        fail, kabur = _padan(lokasi, indeks_lokasi())
        if not fail:
            raise SystemExit(f"lokasi tidak dapat dipastikan: {lokasi!r}\n  calon: " + '\n  '.join(kabur))
        rel = fail.relative_to(AKAR).as_posix()
        pemilih[rel] = pemilih_lokasi(fail)
        nota.append(f'lokasi {lokasi!r} -> {rel}')

    bendera: dict[str, bool] = {
        'watak_diperlukan': bool(rangka.get('watak')),
        'lokasi_diperlukan': bool(lokasi),
        'bahasa_ms': True,
    }
    if rangka.get('dialog'):
        bendera['dialog_hadir'] = True
    if intim:
        bendera['adegan_ialah_intim'] = True
    for nama_fokus in rangka.get('fokus') or []:
        kunci = str(nama_fokus).strip().casefold()
        if kunci not in FOKUS_KE_BENDERA:
            raise SystemExit(f"fokus tidak dikenali: {nama_fokus!r}. Pilih: {', '.join(sorted(FOKUS_KE_BENDERA))}")
        for b in FOKUS_KE_BENDERA[kunci]:
            bendera[b] = True
        nota.append(f'fokus {kunci!r} -> {", ".join(FOKUS_KE_BENDERA[kunci])}')
    bendera.update(rangka.get('bendera_tambahan') or {})

    permintaan = {
        'id_permintaan': rangka.get('id_permintaan') or f"RANGKA-{rangka.get('bab', 'X')}-{rangka.get('tajuk', 'tanpa-tajuk')}",
        'id_laluan': id_laluan,
        'pencetus': rangka.get('pencetus') or PENCETUS_SKOP[id_laluan],
        'tugas': {
            'id_bab': f"BAB-{rangka.get('bab', 'X')}",
            'tajuk_bab': rangka.get('tajuk'),
            'tujuan': rangka.get('tujuan'),
            'id_tugas':rangka.get('id_tugas') or rangka.get('id_permintaan'),
            'bahasa': 'ms-MY',
            'masa':scene_time,
            'id_adegan':rangka.get('id_adegan'),
            'pov':resolved_names.get(rangka.get('pov'),rangka.get('pov')),
            'pov_asal':rangka.get('pov'),
            'id_watak':ids,
            'umur_pada_adegan':ages,
            'id_cabang':rangka.get('id_cabang','UTAMA'),
            'id_snapshot':rangka.get('id_snapshot'),
        },
        'pengaktifan_bendera': bendera,
        'pemilih_sumber': pemilih,
    }
    for key in ('fokus_deria','id_posisi','kelayakan','artifak_rujukan','dasar_penyedia','profil_model','had_keluaran','profil_dialek','id_rujukan','segmen_sebelum'):
        if key in rangka:permintaan[key]=rangka[key]
    for key in ('id_bab','urutan_bab','urutan_adegan','id_tugas','id_kontrak_adegan_sumber','kapsul_sebelum_sha256'):
        if key in rangka:permintaan['tugas'][key]=rangka[key]
    if rangka.get('segmen'):
        permintaan['segmen'] = rangka['segmen']
    if rangka.get('rujukan_tambahan'):
        permintaan['rujukan_tambahan'] = rangka['rujukan_tambahan']
    if rangka.get('konteks_dalam_permintaan'):
        permintaan['konteks_dalam_permintaan'] = rangka['konteks_dalam_permintaan']
    nota.append(f'laluan {id_laluan} (skop {skop!r})')
    nota.append(f'{len(bendera)} bendera diterbitkan, {len(pemilih)} fail kanun dipilih')
    return permintaan, nota


def utama() -> int:
    ap = argparse.ArgumentParser(description='Terjemah rangka adegan kepada permintaan konteks.')
    ap.add_argument('rangka')
    ap.add_argument('--keluaran', required=True)
    args = ap.parse_args()
    rangka = baca_yaml(args.rangka)
    permintaan, nota = terjemah(rangka)
    keluaran = Path(args.keluaran)
    if not keluaran.is_absolute():
        keluaran = AKAR / keluaran
    if AKAR not in keluaran.resolve().parents and keluaran.resolve() != AKAR:
        raise SystemExit('keluaran mesti di dalam pokok projek')
    if keluaran.exists():
        raise SystemExit(f'TOLAK_TULIS_GANTI: {keluaran} sudah wujud — buang dahulu')
    from asas_pelaksanaan import tulis_yaml_secara_atom
    tulis_yaml_secara_atom(keluaran,permintaan,refuse_overwrite=True)
    print('RANGKA DITERJEMAH')
    for baris in nota:
        print(f'  {baris}')
    print(f'  keluaran: {keluaran.relative_to(AKAR)}')
    return 0


if __name__ == '__main__':
    raise SystemExit(utama())
