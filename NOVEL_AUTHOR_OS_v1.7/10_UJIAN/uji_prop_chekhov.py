#!/usr/bin/env python3
"""Ujian prop Chekhov: prop yang berjanji mesti terbayar.

Prinsip: bukan setiap lokasi perlu prop Chekhov. Tetapi jika sesuatu prop ditanam,
janji itu mesti lengkap. Ujian menguji janji, bukan memaksa janji.

GAGAL jika:
 1. prop bertanda chekhov tiada fungsi fizikal, tanda hidup atau bayaran;
 2. prop berada dalam ruang yang tidak wujud dalam pelan lantai;
 3. lokasi ada prop chekhov tetapi chekhov.insiden kosong;
 4. prop chekhov tiada status kelulusan;
 5. fungsi_naratif masih bersarang (jalan_cerita berlapis).

AMARAN (bukan gagal): lokasi tanpa sebarang prop chekhov.
"""
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
LOK = AKAR / '02_KANON' / 'PANDUAN_LOKASI'
gagal = []
amaran = []
n_prop = 0
n_lok = 0
n_tanpa = 0

for p in sorted(LOK.rglob('LOK-*.yaml')):
    d = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('lokasi') or {}
    nama = p.name[:7]
    pelan = d.get('pelan_lantai') or {}
    ruang = {r.get('id') for r in (pelan.get('susun_atur') or [])}
    prop = (d.get('prop') or {}).get('ada') or []
    bertanda = [x for x in prop if isinstance(x, dict) and x.get('chekhov')]

    fn = d.get('fungsi_naratif')
    lapis = 0
    while isinstance(fn, dict) and isinstance(fn.get('jalan_cerita'), dict):
        fn = fn['jalan_cerita']
        lapis += 1
    if lapis:
        gagal.append(f'{nama}: fungsi_naratif masih bersarang {lapis} lapis')

    if not bertanda:
        n_tanpa += 1
        amaran.append(f'{nama}: tanpa prop chekhov')
        continue

    n_lok += 1
    insiden = ((d.get('chekhov') or {}).get('insiden') or '')
    if not insiden:
        gagal.append(f'{nama}: ada prop chekhov tetapi chekhov.insiden kosong')

    for x in bertanda:
        n_prop += 1
        label = x.get('nama', '?')
        for medan in ('fungsi', 'tanda_hidup', 'chekhov'):
            if not x.get(medan):
                gagal.append(f'{nama} / {label}: medan {medan} kosong')
        if x.get('ruang') not in ruang:
            gagal.append(f'{nama} / {label}: ruang {x.get("ruang")} tiada dalam pelan')
        if not x.get('status'):
            gagal.append(f'{nama} / {label}: status kelulusan tiada')

for g in gagal:
    print('- GAGAL', g)
print(f'{n_prop} prop chekhov dalam {n_lok} lokasi disemak; '
      f'{len(gagal)} gagal; {n_tanpa} lokasi tanpa prop (amaran)')
sys.exit(1 if gagal else 0)
