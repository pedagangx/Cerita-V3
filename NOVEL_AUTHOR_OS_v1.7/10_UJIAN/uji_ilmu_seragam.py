#!/usr/bin/env python3
"""Ujian set ilmu seragam merentas semua fail yang menyebut cabang ilmu.

VA003 4.1: set ilmu mesti SAMA di mana-mana sahaja disebut, dan setiap cabang mesti ada
rumah dalam KANUN_ILMU. Empat cabang wajib: penunduk, pemanis, penaik aura, pengasih.

GAGAL jika:
 1. KANUN_ILMU hilang cabang;
 2. ada fail yang menyenaraikan cabang tetapi setnya tidak sama dengan empat wajib;
 3. ada fail yang menyebut cabang yang tidak wujud dalam KANUN_ILMU.
"""
import re
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
WAJIB = {'penunduk', 'pemanis', 'penaik aura', 'pengasih'}
gagal = []

K = AKAR / '02_KANON' / 'KANUN_ILMU.yaml'
if not K.exists():
    print('- GAGAL KANUN_ILMU.yaml tiada')
    sys.exit(1)
d = yaml.safe_load(K.read_text(encoding='utf-8')) or {}
ada = {str(c.get('nama')) for c in (d.get('cabang') or [])}
for c in WAJIB - ada:
    gagal.append(f'KANUN_ILMU tiada cabang: {c}')

# tempat yang menyenaraikan cabang sebagai senarai
SENARAI = [
    ('02_KANON/PANDUAN_WATAK/WATAK-001_NAZRI.yaml', 'ilmu', 'jenis'),
]
for rel, induk, medan in SENARAI:
    p = AKAR / rel
    if not p.exists():
        gagal.append(f'{rel} tiada')
        continue
    w = (yaml.safe_load(p.read_text(encoding='utf-8')) or {}).get('watak') or {}
    jenis = set(((w.get(induk) or {}).get(medan)) or [])
    if jenis != WAJIB:
        gagal.append(f'{rel}.{induk}.{medan} = {sorted(jenis)}, bukan empat wajib')

# tempat yang menyenaraikan dalam prosa: buang cabang yang tiada padanan
POLA = re.compile(r'\b(penunduk|pemanis|penaik aura|pengasih)\b', re.I)
for p in sorted((AKAR / '02_KANON').rglob('*.yaml')):
    if p.name == 'KANUN_ILMU.yaml':
        continue
    teks = p.read_text(encoding='utf-8', errors='ignore')
    sebut = {m.group(1).lower() for m in POLA.finditer(teks)}
    if not sebut:
        continue
    asing = sebut - {w.lower() for w in ada}
    for a in asing:
        gagal.append(f'{p.name} menyebut cabang tidak sah: {a}')

for g in gagal:
    print('- GAGAL', g)
print(f'{len(ada)} cabang dalam kanun; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
