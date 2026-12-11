#!/usr/bin/env python3
"""Ujian penyelesai keadaan (A14a).

Lulus apabila: keluar 0; TAHU hanya bila knowers mengandungi watak DAN masa tercapai.
"""
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AKAR / '11_ALAT'))

from penyelesai_keadaan import pengetahuan  # noqa: E402

gagal = 0


def semak(nama, dapat, jangka):
    global gagal
    ok = dapat == jangka
    print(('LULUS' if ok else 'GAGAL'), '|', nama, '|', dapat)
    if not ok:
        gagal += 1


fakta = {'knowers': {'WATAK-001': {'diperoleh_pada': '1996-05-05'}}}
semak('bukan knowers', pengetahuan(fakta, 'WATAK-999', '1996-06-01')[0], 'TIDAK_TAHU')
semak('belum diperoleh', pengetahuan(fakta, 'WATAK-001', '1996-05-01')[0], 'TIDAK_TAHU')
semak('sudah diperoleh', pengetahuan(fakta, 'WATAK-001', '1996-05-05')[0], 'TAHU')
semak('selepas diperoleh', pengetahuan(fakta, 'WATAK-001', '1996-06-01')[0], 'TAHU')
semak('masa kosong -> TAHU', pengetahuan(fakta, 'WATAK-001', None)[0], 'TAHU')
semak('fakta None', pengetahuan(None, 'WATAK-001', '1996-01-01')[0], 'TIDAK_TAHU')

print()
if gagal:
    print(f'{gagal} GAGAL')
    sys.exit(1)
print('semua lulus')
