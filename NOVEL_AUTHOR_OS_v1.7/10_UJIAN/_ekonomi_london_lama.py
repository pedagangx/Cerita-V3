#!/usr/bin/env python3
"""Ujian ekonomi_london_gbp: aritmetik elaun berasingan mesti terbukti, mata wang GBP."""
import glob
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
gagal = []
disemak = 0

for p in (AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml'):
    w = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('watak') or {}
    e = w.get('ekonomi_london_gbp')
    if not e:
        continue
    n = p.name[6:9]
    disemak += 1

    if e.get('mata_wang') != 'GBP':
        gagal.append(f'{n}: mata_wang mesti GBP')

    masuk = (e.get('elaun_sara_gbp') or 0) + (e.get('elaun_penginapan_gbp') or 0)
    if masuk != e.get('jumlah_masuk_gbp'):
        gagal.append(f'{n}: elaun sara+penginapan = {masuk}, bukan {e.get("jumlah_masuk_gbp")}')

    keluar = sum(e.get(k) or 0 for k in ('sewa_bilik_gbp', 'makan_gbp', 'pengangkutan_gbp',
                                         'buku_dan_alat_gbp'))
    if keluar != e.get('jumlah_keluar_gbp'):
        gagal.append(f'{n}: jumlah keluar dikira {keluar}, bukan {e.get("jumlah_keluar_gbp")}')

    if masuk - keluar != e.get('baki_gbp'):
        gagal.append(f'{n}: {masuk} - {keluar} != {e.get("baki_gbp")}')

    if (e.get('elaun_penginapan_gbp') or 0) < (e.get('sewa_bilik_gbp') or 0):
        gagal.append(f'{n}: elaun penginapan kurang daripada sewa')
    lebihan = (e.get('elaun_penginapan_gbp') or 0) - (e.get('sewa_bilik_gbp') or 0)
    if e.get('lebihan_elaun_penginapan_gbp') is not None:
        if e['lebihan_elaun_penginapan_gbp'] != lebihan:
            gagal.append(f'{n}: lebihan elaun {lebihan} tidak sepadan')

    for k in ('bukti_aritmetik', 'nota', 'fasa'):
        if not e.get(k):
            gagal.append(f'{n}: {k} kosong')

for g in gagal:
    print('- GAGAL', g)
print(f'{disemak} dosier disemak; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
