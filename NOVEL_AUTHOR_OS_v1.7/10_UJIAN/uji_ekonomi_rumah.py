#!/usr/bin/env python3
"""Ujian ekonomi semua watak dewasa: angka lengkap, aritmetik baki tepat."""
import glob
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
KANAK = {'041'}
gagal = []
n_semak = 0

for p in sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml')):
    n = p.name[6:9]
    if n in KANAK:
        continue
    w = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('watak') or {}
    e = w.get('ekonomi_rumah') or {}
    if not e:
        gagal.append(f'{n}: ekonomi_rumah tiada')
        continue
    pnd, bln, bak = e.get('pendapatan_rm'), e.get('perbelanjaan_rm'), e.get('baki_rm')
    if None in (pnd, bln, bak):
        gagal.append(f'{n}: angka tidak lengkap')
        continue
    if pnd - bln != bak:
        gagal.append(f'{n}: {pnd} - {bln} != {bak}')
    if not w.get('pekerjaan'):
        gagal.append(f'{n}: pekerjaan kosong')
    if not w.get('rutin_mingguan'):
        gagal.append(f'{n}: rutin kosong')
    if not w.get('luka_batin'):
        gagal.append(f'{n}: luka_batin kosong')
    n_semak += 1

for r in gagal:
    print('- GAGAL', r)
print(f'{n_semak} watak disemak; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
