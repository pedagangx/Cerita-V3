#!/usr/bin/env python3
"""§6: cadangan prop berasaskan profil lokasi.

Cadangan sedia ada dikekalkan. Tambahan dipilih mengikut privasi, jenis dan
ruang yang ada — bukan rawak — dan setiap tambahan ditanda (CADANGAN) supaya
pengarang boleh menilai. Tiada perabot dicampur terus ke pelan.
"""
from __future__ import annotations

import glob
import os
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')

# cadangan mengikut profil; (syarat, senarai)
PERATURAN = [
    (lambda p, j, r, i: p >= 7 and 'rumah' in j, [
        'tuala mandi bersih (CADANGAN)', 'selimut simpanan (CADANGAN)',
        'bantal tambahan (CADANGAN)', 'kain lap lantai (CADANGAN)']),
    (lambda p, j, r, i: p <= 3 and 'awam' in j, [
        'tisu kering (CADANGAN)', 'surat khabar lama sebagai alas (CADANGAN)',
        'jam dinding (CADANGAN)']),
    (lambda p, j, r, i: 'asrama' in j or 'kuarters' in j, [
        'penyangkut pintu (CADANGAN)', 'kain penutup tingkap (CADANGAN)',
        'bakul baju (CADANGAN)']),
    (lambda p, j, r, i: 'hotel' in j, [
        'tuala hotel berlipat (CADANGAN)', 'selimut simpanan dalam almari (CADANGAN)',
        'kad peraturan bilik (CADANGAN)']),
    (lambda p, j, r, i: i >= 3, [
        'kain lap selepas (CADANGAN)', 'tisu kering sisi katil (CADANGAN)']),
]

# ruang intim yang menyekat bunyi atau pandangan
PERATURAN_RUANG = {
    'B1': 'penyekat pintu (CADANGAN)',
    'BA1': 'tuala besar untuk alas (CADANGAN)',
    'RT': 'bantal sofa tambahan (CADANGAN)',
}


def utama(argv: list[str]) -> int:
    sasaran = set(argv) or None
    n = 0
    for p in sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True)):
        lid = os.path.basename(p)[:7]
        if sasaran and lid not in sasaran:
            continue
        d = yaml.safe_load(open(p, encoding='utf-8'))
        lk = d.get('lokasi') or {}
        prop = lk.get('prop') or {}
        cad = list(prop.get('cadangan') or [])

        privasi = int(lk.get('privasi') or 5)
        jenis = str(lk.get('jenis') or '').lower()
        intim = len(prop.get('intim') or [])
        ruang = [str(x.get('id')) for x in (lk.get('pelan_lantai') or {}).get('susun_atur') or []]

        tambah = []
        for syarat, senarai in PERATURAN:
            if syarat(privasi, jenis, ruang, intim):
                tambah += senarai
        for rid, cadangan in PERATURAN_RUANG.items():
            if rid in ruang:
                tambah.append(cadangan)

        # hadkan 3 tambahan baharu sahaja setiap lokasi
        baharu = [x for x in tambah if x not in cad][:3]
        if not baharu:
            continue
        prop['cadangan'] = cad + baharu
        lk['prop'] = prop
        open(p, 'w', encoding='utf-8', newline='').write(
            yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110))
        n += 1
        print(f'{lid}: +{len(baharu)}')
    print(f'{n} fail ditambah cadangan')
    return 0


if __name__ == '__main__':
    sys.exit(utama(sys.argv[1:]))
