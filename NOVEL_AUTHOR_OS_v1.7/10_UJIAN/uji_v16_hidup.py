#!/usr/bin/env python3
"""Penjaga: lima modul V16 mesti kekal boleh import (F10).

Lulus apabila: semua lima import tanpa ralat.
"""
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AKAR / '11_ALAT'))

MODUL = ['kontrak_v16', 'penyemak_syarat_pelaksanaan', 'keadaan_asas', 'transaksi_v16', 'adapter_v16']
gagal = []
for m in MODUL:
    try:
        __import__(m)
        print('LULUS |', m)
    except Exception as e:
        print('GAGAL |', m, '|', type(e).__name__, e)
        gagal.append(m)

print()
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
