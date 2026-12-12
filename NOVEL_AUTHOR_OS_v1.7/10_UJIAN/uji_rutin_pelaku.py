#!/usr/bin/env python3
"""Ujian: setiap pelaku B1 ada pekerjaan DAN rutin mingguan (G5 konsistensi)."""
import glob
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
PELAKU = ['001', '002', '003', '004', '005', '006', '007', '008', '009', '010']
gagal = []

for n in PELAKU:
    g = glob.glob(str(AKAR / '02_KANON' / 'PANDUAN_WATAK' / f'WATAK-{n}_*.yaml'))
    if not g:
        gagal.append(f'{n}: dosier tiada')
        continue
    w = (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}
    if not w.get('pekerjaan'):
        gagal.append(f'{n}: pekerjaan kosong')
    if not w.get('rutin_mingguan'):
        gagal.append(f'{n}: rutin_mingguan kosong')

for r in gagal:
    print('- GAGAL', r)
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
