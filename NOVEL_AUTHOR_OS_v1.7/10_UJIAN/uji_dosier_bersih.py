#!/usr/bin/env python3
"""Ujian dosier: tiada rujukan bab/D0x; tiada bekal bercanggah medan bekal_london.

VA003 4.4e. Dua bahagian:
 1. dosier tidak lagi menyimpan nombor bab atau kod generasi lama;
 2. jika dosier menyebut jumlah bekal London, jumlah itu mesti sama dengan medan
    bekal_london.sumbangan.
"""
import re
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
gagal = []
disemak = 0

BAB = re.compile(r'\b[Bb]ab\s*\d{1,2}\b')
GEN = re.compile(r'\bD[0-9]{1,2}\b')

for p in sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml')):
    w = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('watak') or {}
    n = p.name[6:9]
    disemak += 1

    def semua_teks(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if str(k).startswith(('nota_migrasi', 'pemetaan_lama')):
                    continue
                yield from semua_teks(v)
        elif isinstance(o, list):
            for v in o:
                yield from semua_teks(v)
        elif isinstance(o, str):
            yield o

    kena = []
    for t in semua_teks(w):
        if BAB.search(t):
            kena.append(BAB.search(t).group(0))
        if GEN.search(t):
            kena.append(GEN.search(t).group(0))
    if kena:
        gagal.append(f'{n}: rujukan lapuk {sorted(set(kena))[:4]}')

    # bekal konsisten
    bl = (w.get('bekal_london') or {})
    mentah = bl.get('sumbangan') or bl.get('jumlah')
    m = re.search(r'[\d,]+', str(mentah or ''))
    jumlah_medan = int(m.group(0).replace(',', '')) if m else None
    if jumlah_medan:
        teks_bl = ' '.join(semua_teks(bl))
        rangkaian = bl.get('jumlah_rangkaian_rm')
        for angka in re.findall(r'RM\s?([\d,]+)', teks_bl):
            nilai = int(angka.replace(',', ''))
            if nilai == rangkaian:
                continue          # jumlah keseluruhan enam pemberi, bukan pemberian watak
            if nilai > 100 and nilai != jumlah_medan:
                gagal.append(f'{n}: bekal menyebut RM{nilai}, medan {jumlah_medan}')

for g in gagal:
    print('- GAGAL', g)
print(f'{disemak} dosier diuji; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
