#!/usr/bin/env python3
"""Penyelesai keadaan tunggal (A14a).

Satu tempat untuk: lerai masa, adakah fakta tercapai pada masa adegan, dan siapa tahu.
Pembina pakej dan pengesah memakai fungsi yang sama supaya tidak menyimpang.

Lulus apabila: `uji_penyelesai_keadaan.py` keluar 0.
"""
from __future__ import annotations

from datetime import datetime

FORMAT = (("%Y-%m-%d", 10), ("%Y-%m", 7), ("%Y", 4))


def lerai_masa(nilai: str | None) -> datetime | None:
    """Lerai YYYY / YYYY-MM / YYYY-MM-DD. None jika gagal atau terlalu pendek."""
    if not nilai:
        return None
    teks = str(nilai).strip()[:10]
    for corak, panjang in FORMAT:
        if len(teks) < panjang:
            continue
        try:
            return datetime.strptime(teks[:panjang], corak)
        except ValueError:
            continue
    return None


def tercapai(diperoleh: str | None, masa_adegan: str | None) -> bool:
    """Benar jika fakta sudah diperoleh pada masa adegan.

    Jika mana-mana tidak dapat dilerai, anggap tercapai supaya tiada fakta hilang senyap.
    """
    a = lerai_masa(diperoleh)
    b = lerai_masa(masa_adegan)
    if a is None or b is None:
        return True
    return a <= b


def pengetahuan(butir: dict | None, wid: str, masa: str | None) -> tuple[str, str]:
    """Pulang (status, sebab) bagi satu fakta untuk satu watak.

    status: TAHU | TIDAK_TAHU
    """
    pemilik = (butir or {}).get('knowers') or {}
    if wid not in pemilik:
        return 'TIDAK_TAHU', 'bukan dalam knowers'
    kapan = (pemilik[wid] or {}).get('diperoleh_pada')
    if kapan and masa and not tercapai(kapan, masa):
        return 'TIDAK_TAHU', f'diperoleh kemudian: {kapan}'
    return 'TAHU', 'diperoleh'
