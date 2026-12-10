#!/usr/bin/env python3
"""Lengkapkan perabot setiap ruang mengikut fungsi dan epok.

Perabot sedia ada dikekalkan; yang kurang ditambah daripada pustaka mengikut
fungsi ruang. Hanya perabot munasabah untuk Felda/London 1996 — tiada barang
moden. Idempoten: perabot sedia ada tidak diduplikasi.
"""
from __future__ import annotations

import glob
import os
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')

# Pustaka perabot: sasaran bilangan, kemudian calon mengikut keutamaan.
PUSTAKA = {
    # ---- FOKUS: adegan intim ----
    'bilik utama': (13, [
        'katil', 'tilam', 'bantal', 'selimut lipat', 'cadar berlapis',
        'almari pakaian', 'almari dua pintu', 'meja solek', 'cermin meja solek',
        'kerusi kayu', 'rak', 'kipas siling', 'langsir tebal', 'cermin dinding besar',
        'penyangkut pakaian', 'kotak simpanan bawah katil', 'tikar kecil',
        'lampu meja', 'tuala', 'kain batik', 'minyak urut', 'bedak dan wangian',
    ]),
    'bilik air': (9, [
        'pancuran', 'kolah', 'tandas', 'cermin dinding', 'para sabun',
        'penyidai tuala', 'tuala', 'baldi', 'gayung', 'cangkuk pakaian',
        'pintu berkunci', 'tabir mandi',
    ]),
    'dapur': (11, [
        'sinki', 'dapur memasak', 'meja makan', 'kerusi makan', 'almari kabinet',
        'para pinggan', 'periuk', 'kuali', 'cerek', 'tong beras', 'penapis',
        'peti sejuk', 'tuala dapur', 'meja lipat kecil', 'lampu suluh dapur',
    ]),
    'ruang tamu': (11, [
        'sofa', 'sofa dua tempat duduk', 'meja kayu', 'TV', 'radio', 'rak buku',
        'alas meja bersulam', 'gambar keluarga di dinding', 'kipas meja',
        'tikar mengkuang', 'langsir', 'lampu meja', 'cermin dinding',
        'penyangkut di dinding', 'jam dinding',
    ]),
    # ---- RINGKAS ----
    'bilik': (4, [
        'katil single', 'tilam', 'almari pakaian', 'meja belajar', 'rak', 'langsir',
    ]),
    'bilik tetamu': (4, ['tilam', 'bantal', 'selimut lipat', 'rak', 'langsir']),
    'anjung': (3, ['kerusi rotan', 'tikar mengkuang', 'penyapu lidi']),
    'bilik air kongsi': (4, ['pancuran', 'tandas', 'cermin dinding', 'para sabun']),
    'bilik air ensuite': (4, ['pancuran', 'tandas', 'cermin dinding', 'para sabun']),
    'dapur kongsi': (6, ['sinki', 'dapur memasak', 'peti sejuk', 'meja makan', 'almari kabinet', 'tong sampah']),
    'ruang bersama': (5, ['sofa', 'meja', 'TV', 'rak buku', 'kipas siling']),
}


def lengkap(fungsi: str, sedia: list[str]) -> list[str]:
    if fungsi not in PUSTAKA:
        return sedia
    sasaran, calon = PUSTAKA[fungsi]
    ada = {str(x).lower() for x in sedia}
    hasil = list(sedia)
    for c in calon:
        if len(hasil) >= sasaran:
            break
        if c.lower() in ada:
            continue
        hasil.append(c)
        ada.add(c.lower())
    return hasil


def utama() -> int:
    kira = 0
    for p in sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True)):
        d = yaml.safe_load(open(p, encoding='utf-8'))
        ubah = False
        for x in (d.get('lokasi', {}).get('pelan_lantai') or {}).get('susun_atur') or []:
            f = str(x.get('fungsi') or '').lower()
            sedia = list(x.get('perabot') or [])
            baru = lengkap(f, sedia)
            if baru != sedia:
                x['perabot'] = baru
                ubah = True
                kira += 1
        if ubah:
            open(p, 'w', encoding='utf-8', newline='').write(
                yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110))
    print(f'{kira} ruang dilengkapkan')
    return 0


if __name__ == '__main__':
    sys.exit(utama())
