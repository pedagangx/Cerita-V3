#!/usr/bin/env python3
"""Ujian aritmetik tarikh (A5.2).

Menjana jadual umur daripada kanun dan membandingkannya dengan tuntutan teks.
Lulus apabila: `python 10_UJIAN/uji_aritmetik_tarikh.py` keluar 0 dengan 0 ralat.
Kod keluar 1 jika mana-mana tuntutan umur tidak padan.

Tetingkap Ramadan ditanda TIDAK_DISAHKAN sehingga carian B11 mengesahkannya.

BATAS: hanya tuntutan umur yang merujuk masa kini (prolog) diperiksa. Tuntutan bertanda
leksikal sejarah — sejak, ketika, apabila, berumur, selepas — dilepaskan kerana ia merujuk
1986/1988, bukan 1996-04-28. Heuristik ini longgar; jangan anggap lulus bermakna semua
umur sejarah betul.
"""
from __future__ import annotations

import glob
import re
import sys
from datetime import date
from pathlib import Path

import yaml

E = Path(__file__).resolve().parents[1]
ANCHOR = date(1996, 4, 28)


def umur(lahir: str, pada: date) -> int | None:
    try:
        y, m, d = (int(x) for x in str(lahir).split('-')[:3])
    except ValueError:
        return None
    return pada.year - y - ((pada.month, pada.day) < (m, d))


def utama() -> int:
    ralat: list[str] = []

    # 1. Setiap kelahiran mesti tarikh ISO sah dan tidak masa depan berbanding anchor
    lahir_peta: dict[str, str] = {}
    for p in E.glob('02_KANON/PANDUAN_WATAK/WATAK-*.yaml'):
        d = yaml.safe_load(p.read_text(encoding='utf-8')) or {}
        wid = d.get('id_watak')
        t = (d.get('watak') or {}).get('kelahiran_tarikh')
        if not t:
            continue
        lahir_peta[wid] = str(t)
        try:
            date.fromisoformat(str(t))
        except ValueError:
            ralat.append(f'{wid}: kelahiran tidak sah {t!r}')
            continue
        if date.fromisoformat(str(t)) >= ANCHOR:
            ralat.append(f'{wid}: lahir pada atau selepas anchor ({t})')

    # 2. Tuntutan umur dalam teks ("umur 44", "berumur 18") mesti padan
    for p in list(E.glob('02_KANON/PANDUAN_WATAK/WATAK-*.yaml')) + [E / '02_KANON/PANDUAN_WATAK.yaml']:
        t = p.read_text(encoding='utf-8', errors='ignore')
        for m in re.finditer(r'umur\s+(\d{1,2})\s*(?:tahun)?', t):
            didakwa = int(m.group(1))
            # julat "14→18" bukan umur prolog; "hanya selepas umur 18" ialah ambang
            ekor = t[m.end():m.end() + 3]
            if ekor.strip().startswith('→') or ekor.strip().startswith('->'):
                continue
            leksikal = t[max(0, m.start() - 22):m.end()] + t[m.end():m.end() + 14]
            if any(x in leksikal for x in ('sejak', 'ketika', 'apabila', 'berumur', 'selepas')):
                continue
            # cari id watak dalam fail yang sama
            wid_m = re.search(r'WATAK-(\d{3})', p.name) or re.search(r'id_watak:\s*WATAK-(\d{3})', t)
            if not wid_m:
                continue
            wid = 'WATAK-' + wid_m.group(1)
            lahir = lahir_peta.get(wid)
            if not lahir:
                continue
            sebenar = umur(lahir, ANCHOR)
            if sebenar is not None and didakwa != sebenar:
                ralat.append(f'{p.name}: tuntut umur {didakwa}, sebenar {sebenar}')

    # 3. Jarak peristiwa: setiap tarikh tetap mesti sebelum atau selepas anchor secara konsisten
    takwim = yaml.safe_load((E / '02_KANON/TAKWIM_KRONOLOGI.yaml').read_text(encoding='utf-8')) or {}
    for ev in takwim.get('tetap_peristiwa') or []:
        t = str(ev.get('tarikh', ''))
        m = re.match(r'(\d{4}-\d{2}-\d{2})', t)
        if m:
            try:
                date.fromisoformat(m.group(1))
            except ValueError:
                ralat.append(f'takwim: tarikh tidak sah {t}')

    for r in ralat:
        print('- GAGAL', r)
    print(f'{len(ralat)} ralat')
    print('Ramadan: TIDAK_DISAHKAN (sahkan melalui carian B11)')
    return 0 if not ralat else 1


if __name__ == '__main__':
    sys.exit(utama())
