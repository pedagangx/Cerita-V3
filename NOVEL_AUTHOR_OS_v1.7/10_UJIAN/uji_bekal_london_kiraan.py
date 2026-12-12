#!/usr/bin/env python3
"""Ujian rangkaian bekal London: enam pemberi, jumlah tepat, satu terbuka.

A23 menyenaraikan enam dosier pemberi berjumlah RM9,300. Ayat naratif lama
"lima wanita" lapuk — ujian ini memaksa bilangan dan jumlah kekal sepadan.
"""
import glob
import re
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
JUMLAH = 9300
gagal = []

pemberi = []
for p in sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml')):
    w = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('watak') or {}
    b = w.get('bekal_london')
    if not b:
        continue
    n = p.name[6:9]
    teks = str(b.get('sumbangan') or '')
    m = re.search(r'RM\s*([\d,]+)', teks)
    if not m:
        gagal.append(f'{n}: sumbangan tiada angka RM')
        continue
    pemberi.append((n, int(m.group(1).replace(',', '')), b.get('rahsia')))

jumlah = sum(x[1] for x in pemberi)
if len(pemberi) != 6:
    gagal.append(f'bilangan pemberi {len(pemberi)}, sepatutnya 6')
if jumlah != JUMLAH:
    gagal.append(f'jumlah sumbangan {jumlah}, sepatutnya {JUMLAH}')

terbuka = [n for n, _, r in pemberi if r is False]
if len(terbuka) != 1:
    gagal.append(f'pemberi terbuka {terbuka}, sepatutnya tepat satu')
elif terbuka != ['033']:
    gagal.append(f'pemberi terbuka {terbuka}, sepatutnya 033 Faridah')

for n, _, r in pemberi:
    if r is None:
        gagal.append(f'{n}: medan rahsia tiada')

# BEKAL_LONDON pusat mesti sepadan
nz = (yaml.safe_load(open(AKAR / '02_KANON' / 'PANDUAN_WATAK' / 'WATAK-001_NAZRI.yaml',
                          encoding='utf-8')) or {})['watak']['BEKAL_LONDON']
if nz.get('jumlah_rm') != jumlah:
    gagal.append(f'BEKAL_LONDON jumlah_rm {nz.get("jumlah_rm")} tidak sepadan {jumlah}')
if 'ENAM' not in str(nz.get('rangkaian_rahsia')):
    gagal.append('BEKAL_LONDON rangkaian_rahsia masih tidak menyebut enam')

for g in gagal:
    print('- GAGAL', g)
print(f'{len(pemberi)} pemberi, RM{jumlah}; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
