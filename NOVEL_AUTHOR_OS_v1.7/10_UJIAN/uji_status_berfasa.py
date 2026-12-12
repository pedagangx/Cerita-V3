#!/usr/bin/env python3
"""Ujian status berfasa: status yang BERUBAH dalam tempoh cerita wajib menyatakan fasa.

Peraturan 2.6 (VA003). Pola diterima: status_b1 + status_hubungan, atau status_per_fasa.

Ujian membezakan dua kes supaya tidak memaksa fasa pada status yang stabil sepanjang cerita:
 - GAGAL: status berkahwin/tunang DAN ada penanda perubahan dalam tempoh cerita
   (B1/B2/B3, tahun 1996-2000, "kelak", "selepas", "akan") tetapi tiada fasa;
 - AMARAN: berkahwin/tunang tanpa penanda (mungkin stabil; pengarang sahkan).
 - Dikecualikan: status menyebut kematian (watak sudah mati sebelum cerita).
"""
import re
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
PENANDA = re.compile(r'\b(B[1-5]|19(9[6-9]|2000))\b|\b(kelak|selepas|akan)\b', re.I)
gagal = []
amaran = []
disemak = 0

for p in sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml')):
    w = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('watak') or {}
    n = p.name[6:9]
    sh = str(w.get('status_hubungan') or '')
    if not sh:
        continue
    disemak += 1

    if 'meninggal' in sh.lower():
        continue
    bercirikan_masa = any(k in sh.lower() for k in ('berkahwin', 'isteri', 'suami', 'tunang'))
    if not bercirikan_masa:
        continue

    berfasa = w.get('status_b1') or w.get('status_per_fasa')
    if berfasa:
        spf = w.get('status_per_fasa')
        if spf is not None and (not isinstance(spf, dict) or not spf):
            gagal.append(f'{n}: status_per_fasa bukan pemetaan')
        continue

    teks = f"{sh} {w.get('peranan') or ''} {w.get('nota') or ''}"
    if PENANDA.search(teks):
        gagal.append(f'{n}: status berubah dalam cerita tetapi tiada fasa')
    else:
        amaran.append(n)

for g in gagal:
    print('- GAGAL', g)
print(f'{disemak} dosier disemak; {len(gagal)} gagal; {len(amaran)} amaran '
      f'({", ".join(amaran) if amaran else "tiada"})')
sys.exit(1 if gagal else 0)
