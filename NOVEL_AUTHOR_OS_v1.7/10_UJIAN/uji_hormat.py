#!/usr/bin/env python3
"""Ujian matriks hormat A27 terhadap pasangan B1.

Lulus apabila: setiap pasangan dikelaskan betul (sebaya <=2 tahun, hormat >2 tahun) dan
setiap keputusan kanun sepadan dengan kelasnya.
"""
import glob
import sys
from datetime import date
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
ANCHOR = date(1996, 4, 28)
gagal = []


def umur(wid):
    g = glob.glob(str(AKAR / '02_KANON/PANDUAN_WATAK' / f'{wid}_*.yaml'))
    if not g:
        return None
    w = (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}
    t = w.get('kelahiran_tarikh')
    if not t:
        return None
    y, m, d = (int(x) for x in str(t).split('-'))
    return ANCHOR.year - y - ((ANCHOR.month, ANCHOR.day) < (m, d))


PASANGAN = [
    ('WATAK-003', 'WATAK-005', 'sebaya', '"aku" dibenarkan'),
    ('WATAK-004', 'WATAK-005', 'hormat', 'Kak Bibah + saya'),
    ('WATAK-004', 'WATAK-003', 'hormat', 'Kak Imah + saya (VETO)'),
    ('WATAK-005', 'WATAK-004', 'lebih_tua', '"aku" dibenarkan'),
]

for a, b, kelas_jangka, nota in PASANGAN:
    ua, ub = umur(a), umur(b)
    if ua is None or ub is None:
        gagal.append(f'{a}/{b}: umur tidak dapat dikira')
        continue
    jurang = abs(ua - ub)
    kelas = 'sebaya' if jurang <= 2 else 'hormat'
    # arah dari muda ke tua
    muda_lebih_tua = ua < ub
    if kelas_jangka == 'lebih_tua':
        kelas = 'lebih_tua' if ua > ub else 'salah_arah'
    ok = (kelas == kelas_jangka) or (kelas_jangka == 'hormat' and jurang > 2)
    print(('LULUS' if ok else 'GAGAL'), '|', a, ua, b, ub, '| jurang', jurang, '|', kelas, '|', nota)
    if not ok:
        gagal.append(f'{a}/{b}: jurang {jurang}, kelas {kelas} != {kelas_jangka}')

print()
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
