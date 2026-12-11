#!/usr/bin/env python3
"""Selesaikan baki intim: ruang vs perabot.

Entri prop.intim yang namanya sepadan dengan id atau fungsi ruang ialah RUANG
(bukan perabot) — ia kekal rujukan sahaja. Yang tidak sepadan ialah PERABOT
sebenar dan dimasukkan ke dalam perabot ruangnya supaya ia muncul dalam pelan.
"""
from __future__ import annotations

import glob
import os
import re
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')

KATA_RUANG = ('stor', 'lorong', 'bilik air', 'bilikair', 'bawah pokok', 'kerusi baris',
              'baris belakang', 'halaman', 'kawasan', 'sudut')


def kunci(n) -> str:
    return re.sub(r'[^a-z0-9]', '', str(n).lower())


def ialah_ruang(nama: str, ruang: str, fungsi: dict) -> bool:
    n = str(nama).strip().lower()
    if n in ('luar',):
        return True
    f = str(fungsi.get(ruang) or '').strip().lower()
    if f and (n == f or kunci(n) == kunci(f) or n in f or f in n):
        return True
    return any(n.startswith(k) for k in KATA_RUANG)


def utama(argv: list[str]) -> int:
    sasaran = set(argv) or None
    n = 0
    for p in sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True)):
        lid = os.path.basename(p)[:7]
        if sasaran and lid not in sasaran:
            continue
        d = yaml.safe_load(open(p, encoding='utf-8'))
        lk = d.get('lokasi') or {}
        susun = (lk.get('pelan_lantai') or {}).get('susun_atur') or []
        fungsi = {x.get('id'): x.get('fungsi') for x in susun}
        wujud = {kunci(y.get('nama')) for x in susun for y in x.get('perabot') or []
                 if isinstance(y, dict)}
        ruang_ids = {kunci(x.get('id')) for x in susun}

        pindah = []
        for o in (lk.get('prop') or {}).get('intim') or []:
            if kunci(o.get('nama')) in wujud:
                continue
            r = o.get('ruang')
            if ialah_ruang(o.get('nama'), r, fungsi) or kunci(o.get('nama')) in ruang_ids:
                continue
            pindah.append(o)

        if not pindah:
            continue
        for o in pindah:
            r = o.get('ruang')
            sasaran_ruang = next((x for x in susun if x.get('id') == r), None)
            if sasaran_ruang is None:
                print(f'{lid}: {o["nama"]} ruang {r} tiada, dilangkau')
                continue
            baru = {k: o.get(k) for k in ('nama', 'ciri', 'keadaan', 'simpan', 'fungsi', 'had')
                    if o.get(k) not in (None, '')}
            baru.setdefault('keadaan', 'terpakai')
            sasaran_ruang.setdefault('perabot', []).append(baru)
            print(f'{lid}: {o["nama"]} -> {r}')

        # segarkan indeks prop.ada
        prop = lk.get('prop') or {}
        prop['ada'] = [{'nama': y.get('nama'), 'ruang': x.get('id')}
                       for x in susun for y in x.get('perabot') or [] if isinstance(y, dict)]
        lk['prop'] = prop
        open(p, 'w', encoding='utf-8', newline='').write(
            yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110))
        n += 1
    print(f'{n} fail dikemas')
    return 0


if __name__ == '__main__':
    sys.exit(utama(sys.argv[1:]))
