#!/usr/bin/env python3
"""§8: ganti kod LOK dalam dossier watak dengan nama lokasi.

Kod LOK hanya kekal dalam laluan fail, bukan dalam ayat. Nama pendek digunakan
supaya ayat kekal boleh dibaca.
"""
from __future__ import annotations

import glob
import os
import re
import sys

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WATAK = os.path.join(AKAR, '02_KANON', 'PANDUAN_WATAK')

# bentuk pendek untuk dalam ayat
GANTI = {
    'LOK-003': 'rumah Habibah',
    'LOK-009': 'rumah Naimah',
    'LOK-020': 'rumah jahitan Hashimah',
}


def utama() -> int:
    n = 0
    for p in sorted(glob.glob(os.path.join(WATAK, '**', 'WATAK-*.yaml'), recursive=True)):
        asal = open(p, encoding='utf-8').read()
        baru = asal
        for kod, nama in GANTI.items():
            baru = re.sub(rf'\b{kod}\b(?!_)', nama, baru)
        if baru != asal:
            open(p, 'w', encoding='utf-8', newline='').write(baru)
            n += 1
            print(os.path.basename(p), 'dikemas')
    # laporkan yang masih tinggal
    tinggal = []
    for p in glob.glob(os.path.join(WATAK, '**', 'WATAK-*.yaml'), recursive=True):
        for m in re.findall(r'LOK-\d{3}', open(p, encoding='utf-8').read()):
            tinggal.append((os.path.basename(p), m))
    print(f'{n} fail dikemas; rujukan tinggal: {len(tinggal)}')
    for x in tinggal:
        print('  ', x)
    return 0


if __name__ == '__main__':
    sys.exit(utama())
