#!/usr/bin/env python3
"""Ujian bekal London (A23).

Lulus apabila: enam sumbangan berjumlah 9,300 dan setiap fail ada blok bekal_london
dengan sumber A23.
"""
import glob
import re
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
JANGKA = {'WATAK-002': 3000, 'WATAK-005': 2000, 'WATAK-004': 1500,
          'WATAK-008': 1500, 'WATAK-009': 1000, 'WATAK-033': 300}
JUMLAH = 9300
gagal = []
jum = 0

for wid, jangka in JANGKA.items():
    g = glob.glob(str(AKAR / '02_KANON/PANDUAN_WATAK' / f'{wid}_*.yaml'))
    if not g:
        gagal.append(f'{wid}: dosier tiada')
        continue
    w = (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}
    b = w.get('bekal_london') or {}
    m = re.search(r'RM([\d,]+)', str(b.get('sumbangan') or ''))
    if not m:
        gagal.append(f'{wid}: tiada sumbangan')
        continue
    v = int(m.group(1).replace(',', ''))
    jum += v
    if v != jangka:
        gagal.append(f'{wid}: {v} != {jangka}')
    if 'A23' not in str(b.get('sumber')):
        gagal.append(f'{wid}: sumber bukan A23')

if jum != JUMLAH:
    gagal.append(f'jumlah {jum} != {JUMLAH}')

for r in gagal:
    print('- GAGAL', r)
print(f'{len(gagal)} gagal; jumlah {jum}')
sys.exit(1 if gagal else 0)
