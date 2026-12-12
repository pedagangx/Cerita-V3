#!/usr/bin/env python3
"""Ujian takwim dunia: pertanyaan tekal dan tiada entri cerita bertindih.

Pertanyaan tetap: "28 April 1996, Jitra, hari apa?" mesti menjawab tekal.
"""
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
D = yaml.safe_load(open(AKAR / '02_KANON' / 'TAKWIM_DUNIA.yaml', encoding='utf-8')) or {}
K = yaml.safe_load(open(AKAR / '02_KANON' / 'TAKWIM_KRONOLOGI.yaml', encoding='utf-8')) or {}
gagal = []

for zon in ('malaysia', 'london'):
    if not D.get(zon):
        gagal.append(f'zon {zon} tiada')
        continue
    for kump in D[zon].values():
        for e in (kump if isinstance(kump, list) else []):
            if not isinstance(e, dict):
                continue
            for medan in ('id', 'jenis', 'tajuk', 'kesan_adegan', 'tahap_yakin'):
                if not e.get(medan):
                    gagal.append(f'{zon}: entri {e.get("id", "?")} tiada {medan}')

semua_id = []
for zon in D:
    if isinstance(D[zon], dict):
        for kump in D[zon].values():
            for e in (kump if isinstance(kump, list) else []):
                if isinstance(e, dict):
                    semua_id.append(e.get('id'))
dup = {i for i in semua_id if semua_id.count(i) > 1}
for i in dup:
    gagal.append(f'id berulang: {i}')

# pertanyaan tekal: 28 Apr 1996 ada Entry Raya Haji 27 Apr dalam kronologi
raya = [e for e in K.get('tetap_peristiwa', [])
        if str(e.get('tarikh', '')).startswith('1996-04-27')]
if not raya:
    gagal.append('kronologi tiada entri 27 Apr (Raya Haji)')
# dijawab dua kali mesti sama
jawab = [e.get('peristiwa') for e in raya]
if len(set(jawab)) != 1:
    gagal.append('jawapan Raya Haji tidak tekal')

# dunia tidak menduplikasi entri cerita: tajuk nikah Wahida mesti tiada di sini
teks = str(D)
if 'nikah Wahida' in teks.lower() or 'Wahida bernikah' in teks.lower():
    gagal.append('entri nikah Wahida diduplikasi dalam takwim dunia')

for g in gagal:
    print('- GAGAL', g)
print(f'{len(semua_id)} entri dunia; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
