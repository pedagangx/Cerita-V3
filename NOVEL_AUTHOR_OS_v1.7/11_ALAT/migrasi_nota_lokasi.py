#!/usr/bin/env python3
"""§5e: tambah sejarah_kenangan, nota_penulisan_jangan dan status_migrasi.

sejarah_kenangan diterbit daripada penerangan_fizikal dan pemilik — setiap
entri ditanda CADANGAN kerana ia terbitan, bukan keputusan pengarang.
nota_penulisan_jangan menyenaraikan larangan tetap, termasuk larangan
menggunakan kod LOK dalam rujukan silang.
"""
from __future__ import annotations

import glob
import os
import re
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')

PENANDA = re.compile(
    r'\b(asal|dahulu|kemudian|ubah\s*suai|dibina|ditinggalkan|warisan|buaian lama|'
    r'lama|berkarat|pudar|tinggal|sejak|kali pertama|dulu)\b', re.I)

LARANGAN_UMUM = [
    'Jangan guna kod LOK dalam prosa atau rujukan silang — guna nama pemilik atau nama tempat.',
    'Jangan tambah perabot yang tidak ada dalam pelan tanpa kemas kini pelan dahulu.',
]


def terbit(lk: dict) -> list[str]:
    hasil = []
    for ayat in lk.get('penerangan_fizikal') or []:
        if PENANDA.search(str(ayat)):
            hasil.append(f'CADANGAN: {ayat}')
    return hasil[:4]


def utama(argv: list[str]) -> int:
    sasaran = set(argv) or None
    n = 0
    for p in sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True)):
        lid = os.path.basename(p)[:7]
        if sasaran and lid not in sasaran:
            continue
        d = yaml.safe_load(open(p, encoding='utf-8'))
        lk = d.get('lokasi') or {}

        if not lk.get('sejarah_kenangan'):
            s = terbit(lk)
            if s:
                lk['sejarah_kenangan'] = s

        larang = list(lk.get('nota_penulisan_jangan') or [])
        for x in LARANGAN_UMUM:
            if x not in larang:
                larang.append(x)
        # peringatan khusus ruang intim
        intim = (lk.get('prop') or {}).get('intim') or []
        if intim:
            ruang = sorted({str(o.get('ruang')) for o in intim if o.get('ruang')})
            if ruang:
                nota = (f'Jangan letak aksi intim di luar ruang yang disenaraikan '
                        f'({", ".join(ruang)}) tanpa sebab naratif.')
                if nota not in larang:
                    larang.append(nota)
        lk['nota_penulisan_jangan'] = larang

        lk['status_migrasi'] = 'DISEMBER-LOK-001 diaplikasi 2026-12-11'
        open(p, 'w', encoding='utf-8', newline='').write(
            yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110))
        n += 1
    print(f'{n} fail dikemas kini')
    return 0


if __name__ == '__main__':
    sys.exit(utama(sys.argv[1:]))
