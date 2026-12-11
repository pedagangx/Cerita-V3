#!/usr/bin/env python3
"""Ujian C6: 4 posisi mesti lulus dengan 6 klimaks; kiraan salah mesti ditolak."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile

import yaml

E = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALAT = os.path.join(E, '11_ALAT', 'semak_klimaks.py')


def jalan(data: dict) -> int:
    p = os.path.join(tempfile.gettempdir(), 'klimaks_uji.yaml')
    yaml.safe_dump(data, open(p, 'w', encoding='utf-8'))
    return subprocess.run([sys.executable, ALAT, p], cwd=E,
                          capture_output=True, text=True).returncode


def utama() -> int:
    asas = {'bilangan_posisi': 4, 'jadual_klimaks': [f'K{i}' for i in range(1, 7)]}
    kes = [
        ('4 posisi, 6 klimaks', asas, 0),
        ('5 posisi, 7 klimaks', {'bilangan_posisi': 5,
                                'jadual_klimaks': [f'K{i}' for i in range(1, 8)]}, 0),
        ('4 posisi, 5 klimaks (salah)', {'bilangan_posisi': 4,
                                        'jadual_klimaks': [f'K{i}' for i in range(1, 6)]}, 1),
        ('3 posisi (bawah minimum)', {'bilangan_posisi': 3,
                                     'jadual_klimaks': [f'K{i}' for i in range(1, 6)]}, 1),
        ('Nazri dalam jadual wanita', {'bilangan_posisi': 4,
                                      'jadual_klimaks': [f'K{i}' for i in range(1, 6)] + ['Nazri']}, 1),
    ]
    gagal = 0
    for nama, data, jangka in kes:
        kod = jalan(data)
        ok = kod == jangka
        gagal += 0 if ok else 1
        print(('LULUS' if ok else 'GAGAL'), '|', nama, f'| kod {kod} (jangka {jangka})')
    print(f'\n{len(kes) - gagal}/{len(kes)} betul')
    return 0 if gagal == 0 else 1


if __name__ == '__main__':
    sys.exit(utama())
