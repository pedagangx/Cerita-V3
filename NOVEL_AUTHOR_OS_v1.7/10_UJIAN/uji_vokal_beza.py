#!/usr/bin/env python3
"""Ujian: setiap pasangan pembeza mesti ada vokal dan isyarat yang berbeza (G8b)."""
import glob
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
PASANGAN = [('004', '038'), ('009', '008'), ('003', '023'), ('010', '040'), ('002', '005'), ('007', '006')]
gagal = []

for a, b in PASANGAN:
    vokal = {}
    for n in (a, b):
        g = glob.glob(str(AKAR / '02_KANON' / 'PANDUAN_WATAK' / f'WATAK-{n}_*.yaml'))
        if not g:
            gagal.append(f'{n}: dosier tiada')
            continue
        w = (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}
        v = (w.get('vokal_intim') or {}).get('wanita')
        i = w.get('isyarat_senyap')
        if not v:
            gagal.append(f'{n}: vokal kosong')
        if not i:
            gagal.append(f'{n}: isyarat kosong')
        vokal[n] = str(v)
    if len(vokal) == 2:
        s = set(vokal.values())
        if len(s) < 2:
            gagal.append(f'{a}/{b}: vokal serupa')
        # berkongsi frasa panjang sama
        va, vb = vokal[a].split(';'), vokal[b].split(';')
        if va and vb and va[0].strip() and va[0].strip() == vb[0].strip():
            gagal.append(f'{a}/{b}: frasa vokal pertama sama')

for r in gagal:
    print('- GAGAL', r)
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
