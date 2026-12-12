#!/usr/bin/env python3
"""Ujian nasab dua hala: setiap ikatan ibu/bapa/anak/suami mesti timbal balik."""
import glob
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
W = AKAR / '02_KANON' / 'PANDUAN_WATAK'
gagal = []
semua = {}

for p in W.glob('WATAK-*.yaml'):
    n = p.name[6:9]
    w = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('watak') or {}
    semua[n] = w


def id_dalam(teks):
    if not teks:
        return []
    return [x for x in ('001', '002', '003', '004', '005', '006', '007', '008', '009', '010',
                        '011', '012', '013', '014', '015', '016', '017', '018', '019', '020',
                        '021', '022', '023', '024', '025', '026', '027', '028', '029', '030',
                        '031', '032', '033', '034', '035', '036', '037', '038', '039', '040',
                        '041') if f'WATAK-{x}' in str(teks)]


# 1. ibu/bapa timbal balik dengan anak
for n, w in semua.items():
    for peranan in ('ibu', 'bapa'):
        for ibu_bapa in id_dalam(w.get(peranan)):
            pasangan = semua.get(ibu_bapa) or {}
            kel = pasangan.get('keluarga') or {}
            teks = ' '.join(str(x) for x in [
                kel.get('anak'), kel.get('anak_dengan_halimah'),
                kel.get('anak_bersama'), kel.get('adik_beradik')])
            if f'WATAK-{n}' not in teks and str(n) not in str(kel.get('anak')):
                gagal.append(f'{n} menyatakan {peranan} {ibu_bapa}, tetapi {ibu_bapa} tidak menyenaraikan {n} sebagai anak')

# 2. suami/isteri timbal balik
for n, w in semua.items():
    kel = w.get('keluarga') or {}
    for kunci in ('suami', 'isteri'):
        for pas in id_dalam(kel.get(kunci)):
            pasangan = semua.get(pas) or {}
            kel2 = pasangan.get('keluarga') or {}
            teks = ' '.join(str(x) for x in [kel2.get('suami'), kel2.get('isteri'),
                                             kel2.get('anak'), kel2.get('adik_beradik')])
            if f'WATAK-{n}' not in teks:
                gagal.append(f'{n} menyatakan {kunci} {pas}, tetapi {pas} tidak menyebut {n}')


# 2b. medan atas bapa/ibu mesti sepadan dengan blok keluarga
for n, w in semua.items():
    kel = w.get('keluarga') or {}
    for medan, kunci in (('bapa', 'bapa'), ('ibu', 'ibu')):
        atas = id_dalam(w.get(medan))
        blok = id_dalam(kel.get(kunci))
        if atas != blok:
            gagal.append(f'{n}: medan {medan}={atas} tetapi blok keluarga={blok}')

# 2c. anak mesti berpatronimik
for n, w in semua.items():
    nama = str(w.get('nama_penuh') or '')
    kel = w.get('keluarga') or {}
    ada_ibu_bapa = bool(kel.get('bapa') or kel.get('ibu'))
    if ada_ibu_bapa and w.get('jantina') == 'perempuan' and ' binti ' not in nama:
        gagal.append(f'{n}: nama perempuan tiada patronimik: {nama}')
    if ada_ibu_bapa and w.get('jantina') == 'lelaki' and ' bin ' not in nama:
        gagal.append(f'{n}: nama lelaki tiada patronimik: {nama}')

# 3. adik_beradik timbal balik
for n, w in semua.items():
    kel = w.get('keluarga') or {}
    for sdr in id_dalam(kel.get('adik_beradik')):
        pasangan = semua.get(sdr) or {}
        kel2 = pasangan.get('keluarga') or {}
        if f'WATAK-{n}' not in str(kel2.get('adik_beradik')):
            gagal.append(f'{n} menyenaraikan adik-beradik {sdr}, tetapi {sdr} tidak menyenaraikan {n}')

for r in gagal:
    print('- GAGAL', r)
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
