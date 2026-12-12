#!/usr/bin/env python3
"""Ujian setiap blok GBP: komponen mesti berjumlah. Satu skema untuk semua.

Skema wajib: komponen_masuk{gaji_gbp, ...}, komponen_keluar{...},
jumlah_masuk_gbp, jumlah_keluar_gbp, baki_gbp, bukti_aritmetik, mata_wang: GBP.

Blok dikesan melalui mata_wang == GBP supaya blok baharu tertangkap tanpa senarai.
"""
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
gagal = []
disemak = 0


def kamus(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from kamus(v)
    elif isinstance(o, list):
        for v in o:
            yield from kamus(v)


for p in sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml')):
    d = (yaml.safe_load(open(p, encoding='utf-8')) or {})
    n = p.name[6:9]
    for blok in kamus(d):
        if blok.get('mata_wang') != 'GBP':
            continue
        label = f'{n}.{str(blok.get("fasa", "?"))[:26]}'
        disemak += 1

        masuk_h = blok.get('komponen_masuk')
        keluar_h = blok.get('komponen_keluar')
        if not isinstance(masuk_h, dict) or not masuk_h:
            gagal.append(f'{label}: komponen_masuk tiada/kosong')
            continue
        if not isinstance(keluar_h, dict) or not keluar_h:
            gagal.append(f'{label}: komponen_keluar tiada/kosong')
            continue

        masuk = sum(v for v in masuk_h.values() if isinstance(v, (int, float)))
        keluar = sum(v for v in keluar_h.values() if isinstance(v, (int, float)))

        if masuk != blok.get('jumlah_masuk_gbp'):
            gagal.append(f'{label}: komponen masuk {masuk} != jumlah_masuk {blok.get("jumlah_masuk_gbp")}')
        if keluar != blok.get('jumlah_keluar_gbp'):
            gagal.append(f'{label}: komponen keluar {keluar} != jumlah_keluar {blok.get("jumlah_keluar_gbp")}')
        if masuk - keluar != blok.get('baki_gbp'):
            gagal.append(f'{label}: {masuk} - {keluar} != baki {blok.get("baki_gbp")}')
        if not blok.get('bukti_aritmetik'):
            gagal.append(f'{label}: bukti_aritmetik tiada')

for g in gagal:
    print('- GAGAL', g)
print(f'{disemak} blok GBP disemak; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
