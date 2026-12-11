#!/usr/bin/env python3
"""Ujian C7: tiada rekod keadaan/kanun menetapkan Nazri bermalam rumah Faridah sebagai fakta pra-B3.

Semakan: mana-mana baris yang menyebut Nazri + bermalam rumah Faridah mesti berada dalam
blok bercaveat fasa, bukan pernyataan tanpa syarat.
"""
from __future__ import annotations

import glob
import os
import re
import sys

import yaml

E = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PETA = os.path.join(E, '02_KANON', 'PETA_PENEMPATAN_FELDA.yaml')
W1 = glob.glob(os.path.join(E, '02_KANON', 'PANDUAN_WATAK', 'WATAK-001_*.yaml'))[0]
W33 = glob.glob(os.path.join(E, '02_KANON', 'PANDUAN_WATAK', 'WATAK-033_*.yaml'))[0]


def utama() -> int:
    gagal = []

    # 1. Peta mesti ada caveat fasa
    peta = yaml.safe_load(open(PETA, encoding='utf-8')) or {}
    catatan = str((peta.get('jadual_bermalam_megat') or {}).get('catatan_nazri_faridah') or '')
    if 'sebelum intim pertama' not in catatan.lower():
        gagal.append('peta: catatan_nazri_faridah tiada caveat fasa')

    # 2. WATAK-001 mesti ada jadual_malam berfasa
    w1 = (yaml.safe_load(open(W1, encoding='utf-8')) or {}).get('watak') or {}
    jm = w1.get('jadual_malam') or {}
    if 'B1_B2' not in jm:
        gagal.append('WATAK-001: jadual_malam tiada kunci fasa B1_B2')
    elif 'Nek Odah' not in str(jm['B1_B2']):
        gagal.append('WATAK-001: B1_B2 bukan Nek Odah')

    # 3. WATAK-033 mesti ada syarat
    w33 = (yaml.safe_load(open(W33, encoding='utf-8')) or {}).get('watak') or {}
    js = ((w33.get('signature_seks') or {}).get('jadual_bersyarat') or {})
    if 'HANYA berkuat kuasa selepas' not in str(js.get('syarat') or ''):
        gagal.append('WATAK-033: syarat jadual tiada')

    # 4. Takwim tidak boleh ada peristiwa tetap "Nazri bermalam rumah Faridah"
    for p in glob.glob(os.path.join(E, '02_KANON', 'TAKWIM_KRONOLOGI.yaml')):
        t = open(p, encoding='utf-8').read()
        for baris in t.splitlines():
            if re.search(r'peristiwa:.*Nazri bermalam rumah Faridah', baris, re.I):
                gagal.append(f'takwim: peristiwa tetap Nazri bermalam Faridah — {baris.strip()[:60]}')

    for g in gagal:
        print('- GAGAL', g)
    print(f'{len(gagal)} gagal')
    return 0 if not gagal else 1


if __name__ == '__main__':
    sys.exit(utama())
