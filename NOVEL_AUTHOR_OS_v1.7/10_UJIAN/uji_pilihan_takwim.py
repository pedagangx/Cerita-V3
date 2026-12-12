#!/usr/bin/env python3
"""Ujian PILIHAN_TAKWIM: tawaran tepat, hari biasa tekal, medan wajib terisi."""
import subprocess
import sys
from datetime import date
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AKAR / '11_ALAT'))
import pilihan_takwim as pt  # noqa: E402

gagal = []

# 1. 19 Mei mesti menawarkan Awal Muharram (18 Mei jatuh dalam tetingkap)
h = pt.bina(date(1996, 5, 19))
id_ = [x['id'] for x in h['cadangan']]
if 'MY-1996-0518' not in id_:
    gagal.append(f'19 Mei tidak menawarkan Awal Muharram; ditawarkan {id_}')

# 2. tarikh bebas mesti "tiada - hari biasa" tanpa ralat
b = pt.bina(date(1996, 2, 3))
if b['keputusan'].get('guna') != 'tiada':
    gagal.append('hari biasa tidak menghasilkan keputusan tiada')
if b['cadangan']:
    gagal.append('hari biasa masih ada cadangan')

# 3. setiap cadangan membawa medan yang diperlukan
for x in h['cadangan']:
    for m in ('id', 'tajuk', 'kesan_adegan', 'tahap_yakin'):
        if not x.get(m):
            gagal.append(f'cadangan {x.get("id")} tiada {m}')

# 4. skema kontrak mewajibkan keputusan_takwim
sk = yaml.safe_load(open(AKAR / '00_KAWALAN' / 'SKEMA_ARTIFAK' / 'skema_kontrak_adegan.yaml',
                         encoding='utf-8'))
if 'keputusan_takwim' not in sk['medan_kandungan_wajib']:
    gagal.append('skema kontrak tidak mewajibkan keputusan_takwim')

# 5. peraturan bercanggah tercatat
if 'adegan menang' not in str(h.get('peraturan_bercanggah')):
    gagal.append('peraturan bercanggah tidak menyatakan adegan menang')

for g in gagal:
    print('- GAGAL', g)
print(f'2 tarikh diuji; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
