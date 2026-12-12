#!/usr/bin/env python3
"""Penjana PILIHAN_TAKWIM: tetingkap ±7 hari di sekeliling tarikh adegan.

Takwim menawar, tidak memaksa. Pilihan yang bercanggah dengan adegan yang sudah
ditulis KALAH; percanggahan direkod, bukan adegan ditulis semula.

Guna:  python 11_ALAT/pilihan_takwim.py 1996-05-19
"""
import sys
from datetime import date, timedelta
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
D = yaml.safe_load(open(AKAR / '02_KANON' / 'TAKWIM_DUNIA.yaml', encoding='utf-8')) or {}


def tarikh_entri(e):
    t = str(e.get('tarikh') or '')
    return t


def dalam_tetingkap(t, tengah):
    """Tarikh entri sama ada tepat, dalam bulan, atau dalam tetingkap ±7 hari."""
    if not t:
        return False
    if '/' in t or ' ' in t:
        # borang bulan atau julat seperti 1996-05/06
        return t.split('-')[0] == str(tengah.year) and t.split('-')[1][:2] == f'{tengah.month:02d}'
    try:
        return abs((date.fromisoformat(t) - tengah).days) <= 7
    except ValueError:
        return False


def bina(tengah, zon='malaysia'):
    blok = D.get(zon) or {}
    cadangan = []
    for kump, senarai in blok.items():
        if not isinstance(senarai, list):
            continue
        for e in senarai:
            if not isinstance(e, dict) or not dalam_tetingkap(tarikh_entri(e), tengah):
                continue
            cadangan.append({
                'id': e.get('id'),
                'tajuk': e.get('tajuk'),
                'kesan_adegan': e.get('kesan_adegan'),
                'jenis': e.get('jenis'),
                'tahap_yakin': e.get('tahap_yakin'),
            })
    hasil = {
        'tetingkap': f'{(tengah - timedelta(days=7))} hingga {(tengah + timedelta(days=7))}',
        'tarikh_adegan': tengah.isoformat(),
        'zon': zon,
        'cadangan': cadangan,
        'keputusan': {'guna': None},
        'peraturan_bercanggah': ('Jika pilihan bercanggah dengan adegan yang sudah ditulis, '
                                 'adegan menang. Rekod percanggahan, jangan tulis semula prosa.'),
    }
    if not cadangan:
        hasil['keputusan'] = {'guna': 'tiada', 'sebab': 'hari biasa'}
    return hasil


def utama():
    if len(sys.argv) < 2:
        print('guna: pilihan_takwim.py YYYY-MM-DD [zon]')
        return 2
    tengah = date.fromisoformat(sys.argv[1])
    zon = sys.argv[2] if len(sys.argv) > 2 else 'malaysia'
    h = bina(tengah, zon)
    print(yaml.safe_dump(h, allow_unicode=True, sort_keys=False, width=100))
    return 0


if __name__ == '__main__':
    raise SystemExit(utama())
