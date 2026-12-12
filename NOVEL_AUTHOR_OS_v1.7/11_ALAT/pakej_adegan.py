#!/usr/bin/env python3
"""Pakej anchor per adegan (G4).

Saiz sasaran <= 2 KB. Hanya apa yang perlu untuk SATU adegan: identiti, tangga, peringkat,
aras, skor, jendela, sensori, memori, larangan, fasa kitar.

`pakej_penuh` hanya untuk adegan PERLAHAN-KE-EKSTREM; tambah signature, kosa, lejar, rutin.
Lulus apabila: `uji_pakej_adegan.py` keluar 0 dan anchor <= 2048 bait.
"""
from __future__ import annotations

import glob
import json
import os

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _baca(rel: str):
    p = os.path.join(AKAR, rel)
    return yaml.safe_load(open(p, encoding='utf-8')) if os.path.exists(p) else None


def _watak(wid: str) -> dict:
    g = glob.glob(os.path.join(AKAR, '02_KANON', 'PANDUAN_WATAK', f'{wid}_*.yaml'))
    if not g:
        return {}
    return (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('watak') or {}


def _lokasi(lid: str) -> dict:
    g = glob.glob(os.path.join(AKAR, '02_KANON', 'PANDUAN_LOKASI', '**', f'{lid}_*.yaml'),
                  recursive=True)
    if not g:
        return {}
    return (yaml.safe_load(open(g[0], encoding='utf-8')) or {}).get('lokasi') or {}


def _dua(teks, had=110):
    t = ' '.join(str(teks or '').split())
    return t[:had]


def anchor(adegan: dict) -> dict:
    """Bina anchor kecil. `adegan` mesti ada: watak, lokasi, masa, aras_panas, peringkat."""
    w = _watak(adegan['watak'])
    L = _lokasi(adegan['lokasi'])
    p = w.get('psikologi_intim') or {}
    k = w.get('kitar_haid') or {}
    sensori = L.get('ciri_sensori') or {}
    sensori_ringkas = []
    if isinstance(sensori, dict):
        for kk, v in sensori.items():
            if kk == 'era' or len(sensori_ringkas) >= 5:
                continue
            nilai = v[0] if isinstance(v, list) and v else v
            sensori_ringkas.append(_dua(nilai, 70))
    elif isinstance(sensori, list):
        sensori_ringkas = [_dua(x, 70) for x in sensori[:5]]

    return {
        'identiti': {
            'watak': f"{adegan['watak']} {_dua(w.get('nama_penuh'), 40)}",
            'lokasi': f"{adegan['lokasi']} {_dua(L.get('nama_lokasi'), 50)}",
        },
        'tangga': {
            'tahap_wanita': adegan.get('tahap_wanita'),
            'tahap_nazri': adegan.get('tahap_nazri'),
        },
        'peringkat': adegan.get('peringkat'),
        'aras_panas': adegan.get('aras_panas'),
        'pintu': adegan.get('pintu'),
        'skor': {'gas': adegan.get('gas'), 'brek': adegan.get('brek')},
        'jendela': adegan.get('jendela'),
        'sensori': sensori_ringkas,
        'memori': [_dua(x, 90) for x in (adegan.get('memori') or [])[:2]],
        'larangan': adegan.get('larangan') or [],
        'kitar_fasa': k.get('fasa_pada_anchor') or k.get('status'),
        'kategori_persetujuan': adegan.get('kategori_persetujuan') or 'lalai',
    }


def pakej_penuh(adegan: dict) -> dict:
    """Anchor + bahan berat. Hanya untuk PERLAHAN-KE-EKSTREM."""
    a = anchor(adegan)
    w = _watak(adegan['watak'])
    a['signature'] = _dua(_signature(adegan['watak']), 400)
    a['vokal'] = (w.get('vokal_intim') or {}).get('wanita')
    a['kosa'] = (w.get('kosa_intim_dialog') or {}).get('domain_kiasan_dicadang')
    a['lejar'] = _dua(w.get('lejar_fizikal'), 200)
    a['rutin'] = _dua(w.get('rutin_mingguan'), 200)
    return a


def saiz(obj: dict) -> int:
    return len(json.dumps(obj, ensure_ascii=False).encode('utf-8'))


def _signature(wid):
    """Tarik signature watak daripada kanun markdown, jika ada."""
    import os as _os
    q = _os.path.join(AKAR, '02_KANON', 'KANON_SIGNATURE_SEKS_WATAK.md')
    if not _os.path.exists(q):
        return ""
    teks = open(q, encoding='utf-8').read()
    nama = (_watak(wid).get('nama_penuh') or '').split()
    if not nama:
        return ""
    i = teks.find('## ' + nama[0].upper())
    if i < 0:
        return ""
    j = teks.find(chr(10) + '## ', i + 5)
    blok = teks[i:j if j > 0 else i + 600]
    return ' '.join(blok.split())[:400]
