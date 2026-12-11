#!/usr/bin/env python3
"""§5g: susun semula medan lokasi mengikut urutan tetap.

Urutan: id -> lokasi(identiti) -> pemilik -> pelan_lantai -> deria -> prop ->
akses_waktu -> risiko -> naratif -> sejarah_kenangan -> nota_penulisan ->
status_migrasi.

Medan yang tidak dikenali diletakkan di hujung supaya tiada data hilang.
"""
from __future__ import annotations

import glob
import os
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')

# Nama medan sedia ada dipetakan kepada kedudukan dalam susunan tetap.
URUTAN = [
    'pencetus', 'nama_lain', 'nama_lokasi', 'jenis', 'zon', 'bahagian', 'privasi', 'era',
    'induk_lokasi', 'pemilik', 'pemetaan_lot',
    'pelan_lantai', 'bilik_dan_penghuni',
    'penerangan_fizikal', 'ciri_sensori',
    'prop',
    'akses', 'pintu_keluar', 'ruang_bersebelahan', 'garis_pandang', 'jiran_jarak',
    'risiko_intim',
    'fungsi_naratif', 'nota_penulisan',
    'sejarah_kenangan', 'nota_penulisan_jangan',
    'status_migrasi',
]

KEDUDUKAN = {k: i for i, k in enumerate(URUTAN)}


def susun(lk: dict) -> dict:
    dikenali = {k: v for k, v in lk.items() if k in KEDUDUKAN}
    lain = {k: v for k, v in lk.items() if k not in KEDUDUKAN}
    hasil = {}
    for k in sorted(dikenali, key=lambda x: KEDUDUKAN[x]):
        hasil[k] = dikenali[k]
    hasil.update(lain)
    return hasil


def utama() -> int:
    n = 0
    for p in sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True)):
        d = yaml.safe_load(open(p, encoding='utf-8'))
        lk = d.get('lokasi') or {}
        baru = susun(lk)
        if list(baru) == list(lk):
            continue
        d['lokasi'] = baru
        open(p, 'w', encoding='utf-8', newline='').write(
            yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110))
        n += 1
    print(f'{n} fail disusun semula')
    return 0


if __name__ == '__main__':
    sys.exit(utama())
