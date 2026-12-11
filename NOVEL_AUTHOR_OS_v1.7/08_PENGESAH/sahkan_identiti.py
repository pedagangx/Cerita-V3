#!/usr/bin/env python3
"""Pengesah WP7: identiti watak, alias, matriks panggilan, panjang bab.

Kod keluar 1 jika ada kegagalan supaya boleh dijadikan pagar.
"""
from __future__ import annotations

import glob
import os
import re
import sys

import yaml

E = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = os.path.join(E, '02_KANON')


def utama() -> int:
    gagal = []

    # 1. Identiti: nama penuh dan id unik
    nama, id_ = {}, {}
    for p in glob.glob(os.path.join(K, 'PANDUAN_WATAK', 'WATAK-*.yaml')):
        d = yaml.safe_load(open(p, encoding='utf-8'))
        n = (d.get('watak') or {}).get('nama_penuh')
        i = d.get('id_watak')
        nama.setdefault(n, []).append(i)
        id_.setdefault(i, []).append(os.path.basename(p))
    for n, v in nama.items():
        if len(v) > 1:
            gagal.append(f'identiti: nama berulang {n} -> {v}')
    for i, v in id_.items():
        if len(v) > 1:
            gagal.append(f'identiti: id berulang {i}')

    # 2. Alias: setiap nama penuh mesti ada dalam ALIAS_WATAK
    pa = os.path.join(E, '00_KAWALAN', 'ALIAS_WATAK.yaml')
    if os.path.exists(pa):
        alias = (yaml.safe_load(open(pa, encoding='utf-8')) or {}).get('alias') or {}
        for n, v in nama.items():
            kunci = re.sub(r'[^a-z0-9]', '', str(n).lower())
            if kunci not in alias:
                gagal.append(f'alias: {n} ({v[0]}) tiada dalam ALIAS_WATAK')
    else:
        gagal.append('alias: ALIAS_WATAK.yaml tiada')

    # 3. Matriks panggilan: id mesti wujud
    pm = os.path.join(E, '00_KAWALAN', 'MATRIKS_PANGGILAN.yaml')
    if os.path.exists(pm):
        m = yaml.safe_load(open(pm, encoding='utf-8')) or {}
        semua = set(id_)
        for kumpulan, senarai in (m.get('penutur') or {}).items():
            for x in senarai or []:
                wid = str(x).split()[0]
                if wid not in semua:
                    gagal.append(f'panggilan: {wid} dalam {kumpulan} tiada dosier')
    else:
        gagal.append('panggilan: MATRIKS_PANGGILAN.yaml tiada')

    # 4. Panjang bab: tiada kunci maks
    pk = os.path.join(E, '01_PROJEK', 'KONTRAK_NARATIF.yaml')
    if os.path.exists(pk):
        d = yaml.safe_load(open(pk, encoding='utf-8')) or {}
        pb = d.get('panjang_bab') or {}
        if not pb.get('min') or not pb.get('sasaran'):
            gagal.append('panjang: min atau sasaran tiada')
        if 'maks' in pb and 'maks_mutlak' in str(pb):
            gagal.append('panjang: masih ada maks')

    # 5. Tindakan lebihan disebut
    if 'tindakan_lebihan' not in str(yaml.safe_load(open(pk, encoding='utf-8')) if os.path.exists(pk) else ''):
        gagal.append('panjang: tindakan_lebihan tiada')

    for g in gagal:
        print('- GAGAL', g)
    print(f'jumlah gagal: {len(gagal)}')
    return 0 if not gagal else 1


if __name__ == '__main__':
    sys.exit(utama())
