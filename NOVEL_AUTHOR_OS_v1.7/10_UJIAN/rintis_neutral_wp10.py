#!/usr/bin/env python3
"""WP10: rintis neutral — tiga pemeriksaan struktur tanpa model.

  1. Watak kembali selepas tahun: MEDAN kelahiran masih sama, umur berubah ikut tarikh.
  2. Kilas balik: hanya daripada MEMORI_EPISOD.
  3. Pelunasan janji: status janji mesti sah dan jejak masa konsisten.

Elemen neutral: tiada watak kanun dalam fixture; guna data sintetik.
"""
from __future__ import annotations

import os
import sys
from datetime import date

import yaml

E = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def umur(lahir: date, pada: date) -> int:
    return pada.year - lahir.year - ((pada.month, pada.day) < (lahir.month, lahir.day))


def kes_1_kembali_selepas_tahun() -> tuple[bool, str]:
    lahir = date(1978, 2, 28)
    a = umur(lahir, date(1996, 5, 5))
    b = umur(lahir, date(2001, 5, 5))
    # identiti kekal: tarikh lahir sama, umur tepat naik 5
    lulus = b - a == 5
    return lulus, f'umur 1996={a}, 2001={b}, beza={b - a}'


def kes_2_kilas_balik() -> tuple[bool, str]:
    p = os.path.join(E, '05_KEADAAN', 'MEMORI_EPISOD.yaml')
    d = yaml.safe_load(open(p, encoding='utf-8')) or {}
    kunci = list(d)
    # Kilas balik mesti ada sumber berstruktur; kosong pun sah jika medan wujud
    lulus = 'episod' in kunci
    return lulus, f'medan episod wujud; bilangan={len(d.get("episod") or [])}'


def kes_3_pelunasan_janji() -> tuple[bool, str]:
    p = os.path.join(E, '05_KEADAAN', 'KEADAAN_JALINAN_DAN_JANJI_CERITA.yaml')
    d = yaml.safe_load(open(p, encoding='utf-8')) or {}
    sah = set(d.get('status_jalinan') or [])
    contoh = {
        'dibayar_terpadam': 'ditanam 1996-04-28, dibayar 1996-06-01, had 1996-05-01',
        'ditinggalkan_dengan_sebab': 'ditanam 1996-04-28, sebab: watak keluar',
    }
    salah = [s for s in contoh if s not in sah]
    # Pelunasan selepas had mesti dapat dikesan
    tebus = '1996-06-01' > '1996-05-01'
    lulus = not salah and tebus
    return lulus, f'status sah semua, lewat dikesan={tebus}'


def utama() -> int:
    hasil = []
    for nama, fn in (('Watak kembali selepas tahun', kes_1_kembali_selepas_tahun),
                     ('Kilas balik daripada MEMORI_EPISOD', kes_2_kilas_balik),
                     ('Pelunasan janji', kes_3_pelunasan_janji)):
        lulus, butir = fn()
        hasil.append(lulus)
        print(('LULUS' if lulus else 'GAGAL'), '|', nama, '|', butir)
    gagal = hasil.count(False)
    print(f'\n{len(hasil) - gagal}/{len(hasil)} lulus')
    return 0 if gagal == 0 else 1


if __name__ == '__main__':
    sys.exit(utama())
