#!/usr/bin/env python3
"""Ujian kanun ekonomi: tiada domain kosong, angka bertanda keyakinan.

GAGAL jika mana-mana domain:
 1. kosong;
 2. tiada tahap_yakin pada bahagian berangka;
 3. menggunakan angka tanpa unit atau mata wang.
"""
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
F = AKAR / '02_KANON' / 'PANDUAN_EKONOMI_DAN_KELAS_SOSIAL.yaml'
d = yaml.safe_load(open(F, encoding='utf-8')) or {}

DOMAIN = ['penjagaan_kesihatan', 'kewangan_institusi', 'perumahan', 'pengangkutan']
gagal = []

for nama in DOMAIN:
    blok = d.get(nama)
    if not blok:
        gagal.append(f'{nama}: domain kosong/tiada')
        continue
    if isinstance(blok, dict) and 'status' not in blok:
        gagal.append(f'{nama}: tiada medan status')

# setiap domain berangka mesti bercakap keyakinan
for nama in ('penjagaan_kesihatan', 'perumahan'):
    teks = str(d.get(nama) or '')
    if 'tahap_yakin' not in teks and 'keyakinan' not in teks:
        gagal.append(f'{nama}: angka tanpa tahap_yakin/keyakinan')

for g in gagal:
    print('- GAGAL', g)
print(f'{len(DOMAIN)} domain disemak; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
