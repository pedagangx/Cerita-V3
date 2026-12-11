#!/usr/bin/env python3
"""§5d+ : satukan perabot pelan, prop.ada dan prop.intim jadi satu entri setiap perabot.

Keputusan pengarang (2026-12-11): nama daripada prop.intim diutamakan dan setiap
perabot hanya satu entri. Medan daripada ketiga-tiga sumber digabung tanpa
kehilangan. Entri kekal dalam pelan_lantai mengikut ruangnya; prop.intim
menyimpan rujukan kepada entri intim supaya penanda intim tidak hilang.

Padanan dua lapis dalam ruang yang sama:
  1. nama sama tepat
  2. kata dasar sama (katil == katil queen dalam B1)
Baki yang tidak padan kekal berasingan dan dilaporkan.
"""
from __future__ import annotations

import glob
import os
import re
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')

KATA_DASAR = re.compile(
    r'^(katil|tilam|sofa|kerusi|bangku|meja|almari|rak|tab|pancuran|kolah|tandas|'
    r'cermin|langsir|tikar|sejadah|tuala|bantal|selimut|cadar|permaidani|kipas|pintu)',
    re.I)

MEDAN_SIMPAN = ('ciri', 'keadaan', 'simpan', 'fungsi', 'guna', 'had', 'ruang')
KEUTAMAAN = {'intim': 3, 'pelan': 2, 'ada': 1}


def kunci(n) -> str:
    return re.sub(r'[^a-z0-9]', '', str(n).lower())


def dasar(n) -> str:
    m = KATA_DASAR.match(str(n or '').strip())
    return m.group(1).lower() if m else kunci(n)


def kumpul(lk: dict) -> tuple[list, dict]:
    """Kumpul semua entri; pulangkan (entri gabung, peta kunci->indeks ruang)."""
    ruang_pelan = {}
    for x in (lk.get('pelan_lantai') or {}).get('susun_atur') or []:
        for y in x.get('perabot') or []:
            if isinstance(y, dict) and y.get('nama'):
                ruang_pelan.setdefault(kunci(y['nama']), x.get('id'))

    semua = []
    for x in (lk.get('pelan_lantai') or {}).get('susun_atur') or []:
        for y in x.get('perabot') or []:
            if isinstance(y, dict):
                o = dict(y)
                o['ruang'] = o.get('ruang') or x.get('id')
                o['_asal'] = 'pelan'
                semua.append(o)
    prop = lk.get('prop') or {}
    for src in ('ada', 'intim'):
        for o in prop.get(src) or []:
            if isinstance(o, dict):
                o = dict(o)
                if not o.get('ruang'):
                    o['ruang'] = ruang_pelan.get(kunci(o.get('nama')))
                o['_asal'] = src
                semua.append(o)
    return semua, ruang_pelan


def gabung(lk: dict) -> list:
    semua, _ = kumpul(lk)
    entri = {}
    for o in semua:
        nama = str(o.get('nama') or '').strip()
        if not nama:
            continue
        r = str(o.get('ruang') or '')
        calon = [r + '|' + kunci(nama)]
        if r:
            calon.append(r + '|#dasar|' + dasar(nama))
        k = next((c for c in calon if c in entri), None)
        if k is None:
            k = calon[0]
            entri[k] = {'nama': nama, '_keutamaan': 0, '_intim': False}
        for c in calon:
            entri.setdefault(c, entri[k])
        t = entri[k]
        p = KEUTAMAAN[o['_asal']]
        if p > t['_keutamaan']:
            t['nama'] = nama
            t['_keutamaan'] = p
        if o['_asal'] == 'intim':
            t['_intim'] = True
        for m in MEDAN_SIMPAN:
            v = o.get(m)
            if v not in (None, '', []) and not t.get(m):
                t[m] = v

    unik, dilihat = [], set()
    for o in entri.values():
        if id(o) in dilihat:
            continue
        dilihat.add(id(o))
        unik.append(o)
    return unik


def utama(argv: list[str]) -> int:
    sasaran = set(argv) or None
    n = 0
    for p in sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True)):
        lid = os.path.basename(p)[:7]
        if sasaran and lid not in sasaran:
            continue
        d = yaml.safe_load(open(p, encoding='utf-8'))
        lk = d.get('lokasi') or {}
        semua, peta = kumpul(lk)
        kunci_lain = {kunci(o.get('nama')) for o in semua if o['_asal'] != 'pelan'}
        tindih = kunci_lain & set(peta)
        if not tindih:
            continue

        hasil = gabung(lk)
        intim_nama = {o['nama'] for o in hasil if o.get('_intim')}
        for x in (lk.get('pelan_lantai') or {}).get('susun_atur') or []:
            x['perabot'] = [{k: v for k, v in o.items() if not k.startswith('_')}
                            for o in hasil if o.get('ruang') == x.get('id')]
        prop = lk.get('prop') or {}
        # prop.ada = semua nama perabot (indeks); prop.intim = rujukan penuh
        # entri intim supaya penanda intim dan medan adegan tidak hilang.
        prop['ada'] = [{'nama': o['nama'], 'ruang': o.get('ruang')} for o in hasil]
        prop['intim'] = [{k: v for k, v in o.items() if not k.startswith('_')}
                         for o in hasil if o['nama'] in intim_nama]
        lk['prop'] = prop
        open(p, 'w', encoding='utf-8', newline='').write(
            yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110))
        n += 1
        print(f'{lid}: {len(hasil)} perabot, {len(tindih)} pertindihan')
    print(f'{n} fail diproses')
    return 0


if __name__ == '__main__':
    sys.exit(utama(sys.argv[1:]))
