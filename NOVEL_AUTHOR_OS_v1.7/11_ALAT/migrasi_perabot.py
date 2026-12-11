#!/usr/bin/env python3
"""Migrasi §5c: tukar perabot teks kepada objek {nama, ciri, keadaan}.

Hanya perabot yang boleh disentuh atau berbunyi diberi ciri/keadaan. Perabot
latar kekal nama sahaja supaya kos kekal rendah. Ciri diambil daripada
ciri_sensori.sentuhan yang sedia ada, bukan direka.

Penggunaan: python 11_ALAT/migrasi_perabot.py <LOK-001> [LOK-002 ...]
"""
from __future__ import annotations

import glob
import os
import re
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOK = os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI')

# Perabot yang menyentuh badan, memberi bunyi, atau menjadi permukaan.
SENTUH = {
    'katil', 'katil single', 'katil queen', 'katil kahwin', 'tilam', 'cadar',
    'cadar berlapis', 'bantal', 'selimut', 'selimut lipat', 'tikar', 'tikar mengkuang',
    'meja', 'meja kayu', 'meja makan', 'meja solek', 'meja belajar', 'meja lipat kecil',
    'kerusi', 'kerusi kayu', 'kerusi makan', 'kerusi rotan', 'kerusi lipat', 'sofa',
    'almari', 'almari pakaian', 'almari kayu', 'almari kabinet', 'pintu', 'langsir',
    'langsir tebal', 'langsir nipis', 'kipas siling', 'kipas meja', 'kipas berdiri',
    'cermin', 'cermin dinding', 'cermin meja solek', 'pancuran', 'kolah', 'tandas',
}

# Ciri lalai mengikut jenis perabot — hanya jika tiada ciri ditemui dalam fail.
LALAI = {
    'katil': 'spring berderak bila ditekan',
    'katil single': 'spring berderak, sempit untuk dua',
    'katil queen': 'spring berderak bila berat berpindah',
    'katil kahwin': 'spring tua, berderak kuat',
    'tilam': 'kapok padat, penyek di tengah',
    'cadar': 'kapas nipis, mudah berkedut',
    'bantal': 'kapok keras, berbau matahari',
    'selimut': 'kain tebal, hangat',
    'tikar': 'anyaman kasar bila digeser',
    'meja kayu': 'kayu berderit bila ditekan',
    'meja solek': 'cermin kecil, kayu nipis',
    'almari pakaian': 'pintu kayu, berderit bila dibuka',
    'almari kabinet': 'pintu kayu, berderit',
    'langsir': 'kain nipis, boleh dilaraskan',
    'langsir tebal': 'kain tebal, menahan pandangan',
    'pancuran': 'air paip sejuk, tekanan rendah',
    'kolah': 'air sejuk, gayung plastik',
    'pintu': 'daun kayu, selak besi',
}


def kunci_perabot(nama: str) -> str:
    return re.sub(r'\s+', ' ', str(nama).strip().lower())


def ciri_daripada_sensori(lk: dict) -> dict[str, str]:
    """Padankan entri sentuhan kepada nama perabot.

    Entri biasanya bermula dengan nama perabot: 'Tilam lembut tengah cekung'.
    Padanan hanya diterima jika perabot itu memang ada dalam pelan.
    """
    ada = set()
    for x in (lk.get('pelan_lantai') or {}).get('susun_atur') or []:
        for n in x.get('perabot') or []:
            if isinstance(n, str):
                ada.add(kunci_perabot(n))
    peta = {}
    for baris in (lk.get('ciri_sensori') or {}).get('sentuhan') or []:
        teks = str(baris).strip()
        rendah = kunci_perabot(teks)
        for nama in sorted(ada, key=len, reverse=True):
            if rendah.startswith(nama):
                huraian = teks[len(nama):].lstrip(' :—-').strip()
                if huraian:
                    peta.setdefault(nama, huraian)
                break
    return peta


def tukar(nama: str, peta_ciri: dict[str, str]) -> dict:
    k = kunci_perabot(nama)
    entri = {'nama': str(nama).strip()}
    if k in SENTUH or k.split()[0] in SENTUH:
        ciri = peta_ciri.get(k) or LALAI.get(k)
        if ciri:
            entri['ciri'] = ciri
            # Keadaan hanya bermakna jika ada ciri yang menyatakannya.
            entri['keadaan'] = keadaan_daripada(ciri)
    return entri


def keadaan_daripada(ciri: str) -> str:
    """Terbit keadaan daripada ciri, bukan nilai lalai kosong."""
    c = ciri.lower()
    if any(x in c for x in ('cekung', 'penyek', 'kendur', 'tua', 'lama', 'pudar', 'berderak')):
        return 'terpakai'
    if any(x in c for x in ('baru', 'kencang', 'kemas')):
        return 'baik'
    return 'terpakai'


def utama(argv: list[str]) -> int:
    sasaran = set(argv) or None
    jumlah = 0
    for p in sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True)):
        lid = os.path.basename(p)[:7]
        if sasaran and lid not in sasaran:
            continue
        d = yaml.safe_load(open(p, encoding='utf-8'))
        lk = d.get('lokasi') or {}
        peta = ciri_daripada_sensori(lk)
        ubah = 0
        for x in (lk.get('pelan_lantai') or {}).get('susun_atur') or []:
            perabot = x.get('perabot') or []
            if not perabot or isinstance(perabot[0], dict):
                continue
            x['perabot'] = [tukar(n, peta) for n in perabot]
            ubah += len(perabot)
        if ubah:
            open(p, 'w', encoding='utf-8', newline='').write(
                yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110))
            jumlah += ubah
            print(f'{lid}: {ubah} entri ditukar')
    print(f'{jumlah} entri keseluruhan')
    return 0


if __name__ == '__main__':
    sys.exit(utama(sys.argv[1:]))
