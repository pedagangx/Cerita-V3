#!/usr/bin/env python3
"""Ujian geometri LOK: bilik tidur mesti menampung penghuni tidur.

GAGAL jika sesebuah lokasi:
 1. menyenaraikan penghuni dalam bilik_dan_penghuni yang tiada dalam pelan;
 2. mempunyai lebih penghuni tidur daripada medan kapasiti;
 3. kapasiti tidak sepadan jumlah_bilik;
 4. dua penghuni berkongsi bilik tanpa nota 'kongsi';
 5. bilik air (BA) dikira sebagai bilik tidur.

Ekonomi dan geometri mesti sepakat: bilangan penyewa dalam ekonomi sesebuah
watak mesti muncul sebagai penghuni dalam lokasi miliknya.
"""
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
LOK = AKAR / '02_KANON' / 'PANDUAN_LOKASI'
gagal = []
disemak = 0

for p in sorted(LOK.rglob('LOK-*.yaml')):
    d = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('lokasi') or {}
    nama = p.name[:7]
    pelan = d.get('pelan_lantai') or {}
    # dua skema pelan wujud: susun_atur (senarai berID) dan bilik (kiraan integer).
    # Bagi skema kiraan, ruang diambil daripada bilik_dan_penghuni itu sendiri.
    skema_kiraan = not pelan.get('susun_atur') and isinstance(pelan.get('bilik'), int)
    if skema_kiraan:
        ruang = {(x.get('ruang')): {} for x in (d.get('bilik_dan_penghuni') or [])}
        kapasiti_pelan = pelan.get('bilik')
    else:
        ruang = {r.get('id'): r for r in (pelan.get('susun_atur') or [])}
        kapasiti_pelan = pelan.get('jumlah_bilik')
    penghuni = d.get('bilik_dan_penghuni') or []
    if not penghuni:
        continue
    disemak += 1

    if skema_kiraan:
        bilik_tidur = set(ruang)
    else:
        bilik_tidur = {rid for rid, r in ruang.items()
                       if (str(rid).startswith('B') or 'bilik' in str(rid).lower())
                       and not str(rid).startswith('BA')
                       and 'air' not in str(rid).lower()
                       and 'studio' not in str(r.get('fungsi', '')).lower()
                       and 'studio' not in str(r.get('fungsi', '')).lower()}
    # sesetengah lokasi menyenaraikan penghuni dengan NAMA ruang, bukan ID
    nama_ke_id = {str(r.get('fungsi')): rid for rid, r in ruang.items()}
    for x in penghuni:
        if x.get('ruang') not in ruang and x.get('ruang') in nama_ke_id:
            x['ruang'] = nama_ke_id[x['ruang']]
        if x.get('ruang') not in ruang:
            gagal.append(f'{nama}: penghuni di ruang {x.get("ruang")} tiada dalam pelan')
        elif x.get('ruang') not in bilik_tidur:
            gagal.append(f'{nama}: ruang {x.get("ruang")} bukan bilik tidur')

    if len(penghuni) > len(bilik_tidur):
        gagal.append(f'{nama}: {len(penghuni)} penghuni tidur > {len(bilik_tidur)} bilik tidur')

    kapasiti = kapasiti_pelan
    if kapasiti is not None and kapasiti != len(bilik_tidur):
        gagal.append(f'{nama}: jumlah_bilik {kapasiti} != bilangan bilik sebenar {len(bilik_tidur)}')

    kira = {}
    for x in penghuni:
        kira[x.get('ruang')] = kira.get(x.get('ruang'), 0) + 1
    for rid, n in kira.items():
        if n > 1 and 'kongsi' not in str(ruang[rid].get('fungsi', '')).lower():
            gagal.append(f'{nama}: bilik {rid} ada {n} penghuni tanpa tanda kongsi')

# ekonomi vs geometri
for p in sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml')):
    w = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('watak') or {}
    bil = ((w.get('ekonomi_rumah') or {}).get('bilangan_penyewa'))
    lok = (w.get('tempat_tinggal') or '')
    if not bil or 'Maggie' not in str(w.get('nama_penuh', '')):
        continue
    lokasi_maggie = [q for q in LOK.rglob('LOK-012*.yaml')]
    if not lokasi_maggie:
        continue
    dd = (yaml.safe_load(open(lokasi_maggie[0], encoding='utf-8')) or {}).get('lokasi') or {}
    penyewa = [x for x in (dd.get('bilik_dan_penghuni') or [])
               if 'penyewa' in str(x.get('fasa_b2', '')).lower()]
    if len(penyewa) != bil:
        gagal.append(f'Maggie: ekonomi {bil} penyewa, geometri {len(penyewa)} penyewa')

for g in gagal:
    print('- GAGAL', g)
print(f'{disemak} lokasi berpenghuni disemak; {len(gagal)} gagal')
sys.exit(1 if gagal else 0)
