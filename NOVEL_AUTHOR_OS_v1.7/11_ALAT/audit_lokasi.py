#!/usr/bin/env python3
"""Audit kanun lokasi: struktur dan percanggahan dalaman.

Dimensi:
  A  jumlah_bilik vs bilik tidur sebenar
  B  ID bilik pendua, hilang, tidak sah
  C  pintu merujuk ruang yang tidak wujud
  D  penghuni melebihi tempat tidur
  E  penghuni tersenarai dilarang
  F  fasa 1 masih BELUM_DIPUTUSKAN
  G  ejaan nama watak tidak sepadan dosier
  H  era di luar takwim
  I  prop pendua
  J  objek intim pada privasi rendah
  K  ID fail, zon folder, pencetus bertindih
  L  medan wajib kosong, status dikunci tanpa lengkap
  M  prop ruang tidak wujud
  N  tag akses tanpa dosier
  O  lot peta tidak wujud, varian bercanggah
  P  rujukan LOK mati
  Q  fail tanpa rujukan indeks

Penggunaan: python 11_ALAT/audit_lokasi.py
"""
from __future__ import annotations

import glob
import os
import re
import sys
from collections import defaultdict

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')
WAT = os.path.join(AKAR, '02_KANON', 'PANDUAN_WATAK')
ARKIB = os.path.join(AKAR, '02_KANON', '_ARKIB')

laporan = defaultdict(list)
nama_lokasi_lihat = defaultdict(list)


def baca(p):
    return yaml.safe_load(open(p, encoding='utf-8'))


def kunci(n):
    return re.sub(r'[^a-z]', '', str(n).lower())


def _nama_perabot(y) -> str:
    """Terima perabot bentuk teks lama atau objek v2."""
    if isinstance(y, dict):
        return str(y.get('nama') or '').lower()
    return str(y).lower()


# ---------- indeks ----------
dosier = {}
nama_sah = {}
for f in glob.glob(os.path.join(WAT, '*.yaml')):
    d = baca(f)
    dosier[d.get('id_watak')] = d
    w = d.get('watak') or {}
    for n in [w.get('nama_penuh'), w.get('nama_panggilan')]:
        if n:
            for bahagian in [str(n)] + re.split(r'[^A-Za-z]+', str(n)):
                if len(bahagian) > 2:
                    nama_sah[kunci(bahagian)] = d['id_watak']


def id_daripada_tag(tag):
    t = kunci(tag.lstrip('#'))
    if t in nama_sah:
        return nama_sah[t]
    for gelar in ('dato', 'datin', 'dr', 'ustaz', 'ustazah', 'haji', 'kak', 'pak', 'mak'):
        if t.startswith(gelar):
            sisa = t[len(gelar):]
            if sisa in nama_sah:
                return nama_sah[sisa]
            for n, wid in nama_sah.items():
                if sisa and sisa in n:
                    return wid
    for n, wid in nama_sah.items():
        if t and len(t) >= 5 and (t in n or n in t):
            return wid
    return None


peta = baca(os.path.join(AKAR, '02_KANON', 'PETA_PENEMPATAN_FELDA.yaml'))
lot_peta = {}
for lot_id, lot in (peta.get('rumah_bernama') or {}).items():
    lot_peta[lot_id] = {'blok': lot.get('blok'), 'varian': lot.get('varian_rumah'),
                        'pemilik': lot.get('nama'), 'lokasi': lot.get('id_lokasi')}

kron = baca(os.path.join(AKAR, '02_KANON', 'TAKWIM_KRONOLOGI.yaml'))
tahun_kron = [int(x) for x in re.findall(r'\b(19\d{2}|20\d{2})\b', str(kron.get('epok') or ''))]

fail = sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True))
id_wujud = {baca(p).get('id_lokasi') for p in fail}
pencetus = defaultdict(list)
id_terlihat = defaultdict(list)
lot_berfail = set()

for p in fail:
    d = baca(p)
    lk = d.get('lokasi') or {}
    nf = os.path.basename(p)
    lid = d.get('id_lokasi')
    pl = lk.get('pelan_lantai') or {}
    susun = pl.get('susun_atur') or []
    ids = [x.get('id') for x in susun]
    fungsi = {x.get('id'): str(x.get('fungsi') or '').lower() for x in susun}
    teks = open(p, encoding='utf-8').read()
    id_terlihat[lid].append(nf)
    nl = re.sub(r'[^a-z]', '', str(lk.get('nama_lokasi') or '').lower())
    if nl:
        nama_lokasi_lihat[nl].append(lid)

    # K
    if not nf.startswith(str(lid) + '_'):
        laporan['K_ID_TIDAK_SEPADAN_NAMA_FAIL'].append(f'{nf}: id {lid}')
    folder = os.path.basename(os.path.dirname(p)).lower()
    if lk.get('zon') and lk['zon'].lower() != folder:
        laporan['K_ZON_TIDAK_SEPADAN_FOLDER'].append(f'{nf}: {lk["zon"]} vs {folder}')
    for t in [lk.get('pencetus')] + list(lk.get('nama_lain') or []):
        if t:
            pencetus[t].append(lid)

    # L
    wajib = ['pencetus', 'nama_lokasi', 'jenis', 'zon', 'privasi', 'penerangan_fizikal',
             'pelan_lantai', 'prop', 'ciri_sensori', 'akses',
             'pintu_keluar', 'garis_pandang', 'risiko_intim', 'fungsi_naratif']
    hilang = [k for k in wajib if not lk.get(k)]
    if hilang:
        laporan['L_MEDAN_WAJIB_KOSONG'].append(f'{nf} [{d.get("status")}]: {hilang}')
        if d.get('status') == 'DILULUSKAN_DAN_DIKUNCI':
            laporan['L_DIKUNCI_TIDAK_LENGKAP'].append(f'{nf}: {hilang}')

    # A
    tidur = [i for i, f in fungsi.items() if f.startswith('bilik') and 'air' not in f]
    jb = pl.get('jumlah_bilik')
    if jb is not None and tidur and jb != len(tidur):
        laporan['A_JUMLAH_BILIK_BERCANGGAH'].append(f'{nf}: kata {jb}, ada {len(tidur)}')
    if jb is None and tidur:
        laporan['A_JUMLAH_BILIK_TIADA'].append(f'{nf}: {len(tidur)} bilik, jumlah kosong')

    # B
    for i in set(ids):
        if i and ids.count(i) > 1:
            laporan['B_ID_BILIK_PENDUA'].append(f'{nf}: {i}')
    if any(i is None for i in ids):
        laporan['B_ID_BILIK_HILANG'].append(nf)

    # C
    for x in susun:
        for calon in re.findall(r'\b([A-Z]{1,3}\d{1,2})\b', str(x.get('pintu') or '')):
            if calon not in ids:
                laporan['C_PINTU_RUJUK_RUANG_TIADA'].append(f'{nf} {x.get("id")}: {calon}')

    # M
    for o in list((lk.get('prop') or {}).get('ada') or []) + \
             list((lk.get('prop') or {}).get('intim') or []):
        r = o.get('ruang')
        if r and r != 'LUAR' and r not in ids:
            laporan['M_PROP_RUANG_TIDAK_WUJUD'].append(f'{nf}: {o.get("nama")} di {r}')

    # D: kapasiti tidur per bilik
    for b in lk.get('bilik_dan_penghuni') or []:
        isi = str(b.get('fasa_1_1996') or '')
        if not isi or 'kosong' in isi.lower() or 'belum' in isi.lower():
            continue
        bilik = b.get('ruang')
        if bilik not in ids:
            laporan['D_BILIK_PENGHUNI_TIDAK_WUJUD'].append(f'{nf}: {bilik}')
            continue
        orang = [x.strip() for x in re.split(r'[,;]| dan ', isi) if x.strip()]
        perabot = [_nama_perabot(y) for x in susun if x.get('id') == bilik
                   for y in (x.get('perabot') or [])]
        tempat = [f for f in perabot if 'katil' in f or 'tilam' in f]
        utama = 'utama' in fungsi.get(bilik, '')
        muat = 2 if utama else 1  # katil utama untuk pasangan
        if orang and not tempat:
            laporan['D_BILIK_TANPA_TEMPAT_TIDUR'].append(
                f'{nf} {bilik}: {len(orang)} orang, tiada katil atau tilam')
        elif len(orang) > len(tempat) * (2 if utama else 1):
            laporan['D_BILIK_TERLALU_SESAK'].append(
                f'{nf} {bilik}: {len(orang)} orang, {len(tempat)} tempat tidur')

    # E
    akses = lk.get('akses') or []
    teks_akses = ' '.join(str(x) for x in akses).lower()
    if 'dilarang' in teks_akses:
        selepas = teks_akses.split('dilarang')[-1]
        for b in lk.get('bilik_dan_penghuni') or []:
            for nama in re.split(r'[,;]| dan ', str(b.get('fasa_1_1996') or '')):
                nama = nama.strip().lower()
                if len(nama) > 3 and nama in selepas:
                    laporan['E_PENGHUNI_TERSENARAI_DILARANG'].append(f'{nf} {b.get("ruang")}: {nama}')

    # F
    for b in lk.get('bilik_dan_penghuni') or []:
        if 'BELUM_DIPUTUSKAN' in str(b.get('fasa_1_1996') or ''):
            laporan['F_FASA_1_BELUM_DIPUTUSKAN'].append(f'{nf} {b.get("ruang")}')

    # G
    for tag in set(re.findall(r'#([a-z]{4,})', teks_akses)):
        if kunci(tag) not in nama_sah and not id_daripada_tag(tag):
            hampir = [n for n in nama_sah if kunci(tag)[:4] in n]
            if hampir:
                laporan['G_NAMA_MUNGKIN_SALAH_EJA'].append(f'{nf}: #{tag} ~ {hampir[:2]}')

    # H
    era = str(lk.get('era') or '')
    tahun = [int(x) for x in re.findall(r'\b(19\d{2}|20\d{2})\b', era)]
    if tahun and tahun_kron and (min(tahun) < min(tahun_kron) - 60 or max(tahun) > max(tahun_kron) + 20):
        laporan['H_ERA_LUAR_TAKWIM'].append(f'{nf}: {era}')

    # I — pendua dikira mengikut nama + ruang; nama sama di ruang berbeza sah.
    nama_prop = [(kunci(o.get('nama')), str(o.get('ruang') or ''))
                 for o in (lk.get('prop') or {}).get('ada') or []]
    for x in set(nama_prop):
        if nama_prop.count(x) > 1:
            laporan['I_PROP_PENDUA'].append(f'{nf}: {x[0]} di {x[1]}')

    # J
    ris = lk.get('risiko_intim') or {}
    if lk.get('privasi') is not None and int(lk['privasi']) <= 2 and \
            (lk.get('prop') or {}).get('intim') and not ris.get('sengaja'):
        laporan['J_OBJEK_INTIM_PRIVASI_RENDAH'].append(f'{nf}: privasi {lk["privasi"]}')

    # N
    for tag in set(re.findall(r'#([a-z]{3,})', teks_akses)):
        if not id_daripada_tag(tag):
            laporan['N_TAG_TANPA_DOSIER'].append(f'{nf}: #{tag}')

    # O
    pl2 = lk.get('pemetaan_lot') or {}
    if pl2.get('id_lot'):
        lot_berfail.add(pl2['id_lot'])
        sahih = lot_peta.get(pl2['id_lot'])
        if not sahih:
            laporan['O_LOT_TIADA_DALAM_PETA'].append(f'{nf}: {pl2["id_lot"]}')
        else:
            if pl2.get('varian_rumah') and sahih['varian'] and pl2['varian_rumah'] != sahih['varian']:
                laporan['O_VARIAN_BERCANGGAH_PETA'].append(f'{nf}: fail {pl2["varian_rumah"]} vs peta {sahih["varian"]}')
            if pl.get('varian_rumah') and sahih['varian'] and pl['varian_rumah'] != sahih['varian']:
                laporan['O_PELAN_BERCANGGAH_PETA'].append(f'{nf}: pelan {pl["varian_rumah"]} vs peta {sahih["varian"]}')
            sub = pl2.get('sub_lot_kepada') or lk.get('induk_lokasi')
            if sahih['lokasi'] and sahih['lokasi'] != lid and sub != sahih['lokasi']:
                laporan['O_LOT_MILIK_LOKASI_LAIN'].append(
                    f'{nf}: lot {pl2["id_lot"]} untuk {sahih["lokasi"]}')

    # P
    for ruj in set(re.findall(r'(LOK-\d{3})', teks)):
        if ruj != lid and ruj not in id_wujud and not glob.glob(os.path.join(ARKIB, '**', ruj + '_*'), recursive=True):
            laporan['P_RUJUKAN_LOK_MATI'].append(f'{nf} -> {ruj}')

    # R: prop.ada kosong (kerosakan senyap seragam_lokasi, DISEMBER-LOK-001)
    if not ((lk.get('prop') or {}).get('ada')):
        laporan['R_PROP_KOSONG'].append(nf)

    # Q: medan warisan yang sepatutnya sudah tiada (DISEMBER-LOK-001 §5a)
    for medan in ('gasting_alias', 'lapuk', 'had_akses'):
        if medan in lk:
            laporan['Q_MEDAN_WARISAN_BELUM_DIBUANG'].append(f'{nf}: {medan}')

# K
for lid, fs in id_terlihat.items():
    if len(fs) > 1:
        laporan['K_ID_BERTINDIH'].append(f'{lid}: {fs}')
for t, ids in pencetus.items():
    if len(set(ids)) > 1:
        laporan['K_PENCETUS_BERTINDIH'].append(f'{t}: {sorted(set(ids))}')

# S: nama lokasi pendua (bangunan sama, unit berbeza)
for nl, ids in nama_lokasi_lihat.items():
    if len(set(ids)) > 1:
        laporan['S_NAMA_LOKASI_PENDUA'].append(f'{sorted(set(ids))}: {nl[:60]}')

# R
indeks = open(os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI.yaml'), encoding='utf-8').read()
for p in fail:
    lid = baca(p).get('id_lokasi')
    if str(lid) not in indeks:
        laporan['R_TIADA_DALAM_INDEKS'].append(f'{lid} {os.path.basename(p)}')

print(f'fail lokasi: {len(fail)} | dosier: {len(dosier)} | lot peta: {len(lot_peta)}')
print(f'lot peta berfail: {len(lot_berfail)}')
print(f'jumlah isu: {sum(len(v) for v in laporan.values())}')
print()
for k in sorted(laporan):
    print(f'== {k} ({len(laporan[k])})')
    for x in laporan[k][:14]:
        print('   ', x)
    if len(laporan[k]) > 14:
        print(f'    ... dan {len(laporan[k]) - 14} lagi')
    print()

sys.exit(0 if not laporan else 1)
