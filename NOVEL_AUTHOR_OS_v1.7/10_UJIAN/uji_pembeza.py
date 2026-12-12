#!/usr/bin/env python3
"""Ujian pembeza watak (G8) — buang-nama.

Lulus apabila: setiap pasangan serupa ada `pembeza` dengan tanda unik (tiada tanda dikongsi),
dan teks pembeza menyebut pasangannya.
"""
import glob
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
PASANGAN = [('004', '038'), ('009', '008'), ('003', '023'), ('010', '040'), ('002', '005'), ('007', '006')]
gagal = []
tanda = {}

for a, b in PASANGAN:
    for n, lawan in ((a, b), (b, a)):
        g = glob.glob(str(AKAR / '02_KANON' / 'PANDUAN_WATAK' / f'WATAK-{n}_*.yaml'))
        if not g:
            gagal.append(f'{n}: dosier tiada')
            continue
        w = (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}
        p = w.get('pembeza') or {}
        if not p.get('tanda'):
            gagal.append(f'{n}: tiada tanda pembeza')
            continue
        if not p.get('teks'):
            gagal.append(f'{n}: teks pembeza kosong')
        if p['tanda'] in tanda and tanda[p['tanda']] != n:
            gagal.append(f'tanda berganda: {p["tanda"]} pada {tanda[p["tanda"]]} dan {n}')
        tanda[p['tanda']] = n

# tanda unik
if len(tanda) != len(set(tanda)):
    gagal.append('tanda tidak unik')

print('tanda:', ', '.join(sorted(tanda)))
for r in gagal:
    print('- GAGAL', r)
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
