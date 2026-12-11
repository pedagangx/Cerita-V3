#!/usr/bin/env python3
"""Ujian masa_lerai (A14b, gagal-dahulu).

Lulus apabila: `python 10_UJIAN/uji_masa_lerai.py` keluar 0.
Kod keluar 1 jika mana-mana format sah gagal dilerai atau teks sampah tidak pulang None.

Cacat asal: `strptime(teks[:len(corak)], corak)` memotong mengikut panjang FORMAT,
bukan panjang TEKS ("%Y-%m" panjang 5). Ketiga-tiga format gagal, jadi penapis
pengetahuan sentiasa meluluskan fakta masa depan.
"""
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AKAR / '11_ALAT'))

from bina_pakej_kanon import masa_lerai  # noqa: E402

gagal = 0

def semak(nama, dapat, jangka):
    global gagal
    ok = dapat == jangka
    print(('LULUS' if ok else 'GAGAL'), '|', nama, '|', dapat)
    if not ok:
        gagal += 1

semak('tahun sah', masa_lerai('1996').year, 1996)
semak('bulan sah', masa_lerai('1996-05').month, 5)
semak('hari sah', masa_lerai('1996-05-05').day, 5)
semak('sampah None', masa_lerai('sampah'), None)
semak('kosong None', masa_lerai(''), None)
semak('tahun pendek None', masa_lerai('199'), None)

print()
if gagal:
    print(f'{gagal} GAGAL')
    sys.exit(1)
print('semua lulus')
