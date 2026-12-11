#!/usr/bin/env python3
"""Pengesan formula SEKS-041v2.

Menolak kiraan klimaks yang tidak mematuhi (bilangan_posisi + 2) dan posisi < 4.
Guna: python semak_klimaks.py <fail_rancangan.yaml>
Kod keluar 0 jika lulus, 1 jika gagal.
"""
from __future__ import annotations

import sys


def semak(rancangan: dict) -> list[str]:
    gagal = []
    posisi = rancangan.get('bilangan_posisi')
    if not isinstance(posisi, int):
        return ['bilangan_posisi tiada atau bukan integer']
    if posisi < 4:
        gagal.append(f'posisi {posisi} < 4 minimum')
    jadual = rancangan.get('jadual_klimaks')
    if not isinstance(jadual, list):
        gagal.append('jadual_klimaks tiada')
        return gagal
    dijangka = posisi + 2
    if len(jadual) != dijangka:
        gagal.append(f'klimaks wanita {len(jadual)} tidak sama dengan posisi+2 = {dijangka}')
    # Klimaks Nazri tidak dikira dalam jadual wanita
    if any(str(x).lower().startswith('nazri') for x in jadual):
        gagal.append('klimaks Nazri termasuk dalam jadual_klimaks wanita')
    return gagal


def utama() -> int:
    import yaml

    if len(sys.argv) < 2:
        print('Guna: semak_klimaks.py <fail>')
        return 2
    d = yaml.safe_load(open(sys.argv[1], encoding='utf-8'))
    g = semak(d or {})
    for x in g:
        print('- GAGAL', x)
    print(f'{len(g)} gagal')
    return 0 if not g else 1


if __name__ == '__main__':
    sys.exit(utama())
