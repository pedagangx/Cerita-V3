#!/usr/bin/env python3
"""Ujian cermin induk: PANDUAN_WATAK mesti sama dengan janaan daripada dosier.

VA003 4.11. Induk menyimpan lima medan sahaja: id, nama_penuh, nama_panggilan, kelas,
laluan_fail. GAGAL jika medan lain muncul, jika ada watak hilang, atau jika teks tidak
sepadan dengan dosiernya.
"""
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
INDUK = AKAR / '02_KANON' / 'PANDUAN_WATAK.yaml'
SAH = {'nama_penuh', 'nama_panggilan', 'kelas', 'laluan_fail'}
gagal = []

d = yaml.safe_load(INDUK.read_text(encoding='utf-8')) or {}
cermin = d.get('senarai_watak') or {}

sebenar = {}
for p in sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml')):
    w = (yaml.safe_load(p.read_text(encoding='utf-8')) or {}).get('watak') or {}
    wid = w.get('id_watak') or ('WATAK-' + p.name[6:9])
    sebenar[wid] = (w, p)

for wid in sebenar:
    if wid not in cermin:
        gagal.append(f'{wid} ada dosier tetapi tiada dalam cermin')
for wid in cermin:
    if wid not in sebenar:
        gagal.append(f'{wid} ada dalam cermin tetapi tiada dosier')

for wid, entri in cermin.items():
    lebih = set(entri) - SAH
    if lebih:
        gagal.append(f'{wid} medan terlarang: {sorted(lebih)}')
    w, p = sebenar.get(wid, ({}, None))
    if not p:
        continue
    if entri.get('nama_penuh') != w.get('nama_penuh'):
        gagal.append(f'{wid} nama_penuh tidak sepadan dosier')
    if entri.get('kelas') != w.get('kelas'):
        gagal.append(f'{wid} kelas tidak sepadan dosier')
    if not str(entri.get('laluan_fail', '')).endswith(p.name):
        gagal.append(f'{wid} laluan_fail bukan dosiernya')

for g in gagal:
    print('- GAGAL', g)
print(f'{len(cermin)} watak dalam cermin; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
