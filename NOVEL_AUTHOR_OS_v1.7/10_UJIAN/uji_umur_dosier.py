#!/usr/bin/env python3
"""Ujian konsistensi KEADAAN_UMUR terhadap dosier (A16 diperluas).

Lulus apabila: setiap rekod sepadan dengan kelahiran dan nama dosier, jumlah 41,
dan umur dikira pada anchor 1996-04-28 dengan aritmetik betul.
"""
import glob
import sys
from datetime import date
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
F = AKAR / '05_KEADAAN' / 'KEADAAN_UMUR_DAN_PERINGKAT_KEHIDUPAN.yaml'
ANCHOR = date(1996, 4, 28)

gagal = []


def umur(lahir, pada):
    y, m, d = (int(x) for x in lahir.split('-'))
    return pada.year - y - ((pada.month, pada.day) < (m, d))


d = yaml.safe_load(F.read_text(encoding='utf-8'))
s = d['senarai_watak']

if len(s) != 41:
    gagal.append(f'jumlah rekod {len(s)} bukan 41')
if d.get('anchor_umur') != '1996-04-28':
    gagal.append('anchor_umur tiada atau salah')

for wid, rec in s.items():
    g = glob.glob(str(AKAR / '02_KANON' / 'PANDUAN_WATAK' / f'{wid}_*.yaml'))
    if not g:
        gagal.append(f'{wid}: tiada dosier')
        continue
    w = (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}
    if str(w.get('kelahiran_tarikh')) != rec['kelahiran_tarikh']:
        gagal.append(f"{wid}: kelahiran {rec['kelahiran_tarikh']} != dosier {w.get('kelahiran_tarikh')}")
        continue
    if w.get('nama_penuh') != rec['nama']:
        gagal.append(f'{wid}: nama berbeza')
    betul = umur(rec['kelahiran_tarikh'], ANCHOR)
    if rec['umur_pada_anchor_1996_04_28'] != betul:
        gagal.append(f"{wid}: umur {rec['umur_pada_anchor_1996_04_28']} != {betul}")

for r in gagal:
    print('- GAGAL', r)
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
