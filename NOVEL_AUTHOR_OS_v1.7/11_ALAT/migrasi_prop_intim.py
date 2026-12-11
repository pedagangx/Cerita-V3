#!/usr/bin/env python3
"""§5d: satukan objek_seks ke dalam prop.intim, prop.cadangan dan kanun_era.

Kekalkan keempat-empat medan sedia ada (nama, simpan, fungsi, had, ruang) —
'had' terlalu berguna untuk adegan untuk dibuang. tambah 'keadaan' sebagai
medan v2. objek_seks dibuang selepas dipindahkan.
"""
from __future__ import annotations

import glob
import os
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')

ERA_KAMPUNG = ('1996, Felda Jitra. Tiada alat elektrik keintiman. Radio kotak, TV, '
               'telefon rumah; tiada internet, tiada telefon pintar.')
ERA_LONDON = ('1996 London. Radio, TV, telefon awam dan rumah; internet awam hanya '
              'di kafe mulai ~1998; tiada telefon pintar, tiada WhatsApp.')
ERA_BANDAR = ('1996 Malaysia bandar. Radio, TV, telefon rumah; tiada internet, '
              'tiada telefon pintar.')


def era_untuk(zon: str) -> str:
    z = str(zon or '').lower()
    if z == 'london':
        return ERA_LONDON
    if z.startswith('bandar') or z == 'pulau_pinang':
        return ERA_BANDAR
    return ERA_KAMPUNG


def utama(argv: list[str]) -> int:
    sasaran = set(argv) or None
    n = 0
    for p in sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True)):
        lid = os.path.basename(p)[:7]
        if sasaran and lid not in sasaran:
            continue
        d = yaml.safe_load(open(p, encoding='utf-8'))
        lk = d.get('lokasi') or {}
        os_ = lk.get('objek_seks') or {}
        prop = lk.get('prop') or {}
        if not isinstance(prop, dict):
            prop = {}

        intim_lama = prop.get('intim') or []
        for o in os_.get('sedia') or []:
            if not isinstance(o, dict):
                continue
            intim_lama.append({
                'nama': o.get('nama'),
                'ruang': o.get('ruang') or o.get('simpan'),
                'simpan': o.get('simpan'),
                'fungsi': o.get('fungsi'),
                'had': o.get('had'),
                'keadaan': 'terpakai',
            })
        if intim_lama:
            prop['intim'] = intim_lama

        cad = prop.get('cadangan') or []
        for c in os_.get('cadangan') or []:
            if c not in cad:
                cad.append(c)
        if cad:
            prop['cadangan'] = cad

        prop['kanun_era'] = era_untuk(lk.get('zon'))

        risiko = lk.get('risiko_intim') or {}
        if os_.get('risiko_utama') and not (risiko or {}).get('nota'):
            risiko = dict(risiko)
            risiko['nota'] = os_['risiko_utama']
            lk['risiko_intim'] = risiko

        lk['prop'] = prop
        lk.pop('objek_seks', None)
        open(p, 'w', encoding='utf-8', newline='').write(
            yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110))
        n += 1
    print(f'{n} fail dipindahkan')
    return 0


if __name__ == '__main__':
    sys.exit(utama(sys.argv[1:]))
