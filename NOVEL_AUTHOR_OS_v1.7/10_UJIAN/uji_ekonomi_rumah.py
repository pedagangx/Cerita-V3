#!/usr/bin/env python3
"""Ujian ekonomi rumah: aritmetik baki dan ketekalan dengan pekerjaan."""
import glob
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
W = ['001', '002', '003', '004', '005', '006', '007', '027', '028', '029', '032']
gagal = []

for n in W:
    g = glob.glob(str(AKAR / '02_KANON' / 'PANDUAN_WATAK' / f'WATAK-{n}_*.yaml'))
    if not g:
        gagal.append(f'{n}: dosier tiada')
        continue
    w = (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}
    e = w.get('ekonomi_rumah') or {}
    if not e:
        gagal.append(f'{n}: ekonomi_rumah tiada')
        continue
    p, b, kira = e.get('pendapatan_rm'), e.get('baki_rm'), e.get('perbelanjaan_rm')
    if None in (p, b, kira):
        gagal.append(f'{n}: angka hilang')
        continue
    if p - kira != b:
        gagal.append(f'{n}: {p} - {kira} != {b}')
    if not w.get('pekerjaan'):
        gagal.append(f'{n}: tiada pekerjaan untuk menyokong pendapatan')
    if not e.get('kawasan'):
        gagal.append(f'{n}: tiada kawasan')

for r in gagal:
    print('- GAGAL', r)
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
