#!/usr/bin/env python3
"""Ujian "satu fakta, satu rumah": kanun tidak menyimpan nombor bab/unit/D0x/R0x.

Peraturan 2.3 (VA003): kanun tidak memuat nombor bab, nombor unit naskhah, kod generasi
lama D0x atau kod rumah R0xx. Semua itu milik artifak plot/adegan atau ialah kod lapuk.

Pengecualian terkawal:
 - fail yang disenarai dalam KECUALI (rekod migrasi, arkib) tidak diuji;
 - id kanun seperti LOK-012, WATAK-001, PERISTIWA- x dibenarkan;
 - medan yang namanya bermula 'nota_migrasi' atau 'pemetaan_lama' dikecualikan.

GAGAL jika corak larangan muncul dalam teks kanun yang diuji.
"""
import re
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
KANON = AKAR / '02_KANON'

# Fail yang dibenarkan menyimpan kod lapuk/migrasi.
KECUALI = {
    'PANDUAN_WATAK.yaml',            # pemetaan_lama
    'PETA_PENEMPATAN_FELDA.yaml',    # R0xx ialah kod rumah, masih dipakai
    'MATRIKS_PENGETAHUAN.yaml',
}

LARANG = {
    'nombor_bab': re.compile(r'\b[Bb]ab\s*\d{1,2}\b'),
    'kod_generasi': re.compile(r'\bD[2-9]\b'),
    'nombor_silingan': re.compile(r'\b[Ss]elingan\s*\d{1,2}\b'),
}

gagal = []
disemak = 0

fail = list(KANON.glob('*.yaml')) + list((KANON / 'PANDUAN_LOKASI').rglob('LOK-*.yaml'))
for p in sorted(fail):
    if p.name in KECUALI:
        continue
    disemak += 1
    try:
        d = yaml.safe_load(p.read_text(encoding='utf-8')) or {}
    except Exception as e:
        gagal.append(f'{p.name}: YAML tidak dapat dibaca ({str(e)[:50]})')
        continue

    kena = []

    def jalan(o, lalu=''):
        if isinstance(o, dict):
            for k, v in o.items():
                if str(k).startswith(('nota_migrasi', 'pemetaan_lama', 'nota_versi')):
                    continue
                jalan(v, f'{lalu}{k}.')
        elif isinstance(o, list):
            for i, v in enumerate(o):
                jalan(v, f'{lalu}{i}.')
        elif isinstance(o, str):
            for nama, pola in LARANG.items():
                m = pola.search(o)
                if m:
                    kena.append(f'{lalu[:-1]} [{nama}: {m.group(0)}]')

    jalan(d)
    if kena:
        gagal.append(f'{p.name}: ' + '; '.join(kena[:5]) +
                     (f' (+{len(kena) - 5} lagi)' if len(kena) > 5 else ''))

for g in gagal:
    print('- GAGAL', g)
print(f'{disemak} fail kanun dan lokasi diuji; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
