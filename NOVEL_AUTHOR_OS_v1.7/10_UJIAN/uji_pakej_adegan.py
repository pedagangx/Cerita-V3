#!/usr/bin/env python3
"""Ujian pakej anchor (G4).

Lulus apabila: anchor untuk satu adegan sebenar dijana, <= 2048 bait, dan membawa setiap
medan wajib; pakej_penuh lebih besar tetapi masih membawa anchor.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '11_ALAT'))

from pakej_adegan import anchor, pakej_penuh, saiz  # noqa: E402

ADEGAN = {
    'watak': 'WATAK-004', 'lokasi': 'LOK-002', 'masa': '1996-05-02T21:00+08:00',
    'tahap_wanita': 3, 'tahap_nazri': 3, 'peringkat': 'P3', 'aras_panas': 4, 'pintu': 'separa',
    'gas': 7, 'brek': 5, 'jendela': 'selepas Isyak, Lokman di jeti',
    'memori': ['Adegan pertama di dapur', 'Suis lampu'], 'larangan': ['jangan sebut nama suami'],
    'kategori_persetujuan': 'lalai',
}
WAJIB = ['identiti', 'tangga', 'peringkat', 'aras_panas', 'pintu', 'skor', 'jendela',
         'sensori', 'memori', 'larangan', 'kitar_fasa', 'kategori_persetujuan']

gagal = []
a = anchor(ADEGAN)
s = saiz(a)
print('saiz anchor:', s, 'bait')
if s > 2048:
    gagal.append(f'anchor {s} > 2048')
for m in WAJIB:
    if m not in a:
        gagal.append('medan hilang: ' + m)
if not a['sensori']:
    gagal.append('sensori kosong')
if a.get('kitar_fasa') in (None, ''):
    gagal.append('kitar_fasa kosong')

p = pakej_penuh(ADEGAN)
if saiz(p) <= s:
    gagal.append('pakej_penuh tidak lebih besar')
if 'identiti' not in p:
    gagal.append('pakej_penuh hilang anchor')

for g in gagal:
    print('- GAGAL', g)
print(f'{len(gagal)} gagal')
sys.exit(1 if gagal else 0)
