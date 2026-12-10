#!/usr/bin/env python3
"""Jana pelan lantai berstruktur daripada bilik_dan_penghuni sedia ada.

Varian rumah 1/2/3 berkongsi rangka yang sama; kedudukan bilik ditentukan
oleh varian supaya tidak mereka bentuk dari kosong.

Penggunaan:
    python 11_ALAT/jana_pelan_lantai.py [--semak]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
DIR = AKAR / "02_KANON" / "PANDUAN_LOKASI"
PETA = AKAR / "02_KANON" / "PETA_PENEMPATAN_FELDA.yaml"

# Rangka: fungsi mengikut kedudukan relatif kepada pintu hadapan.
# Varian 1 = lot penjuru 4 bilik; 2 = 5 bilik; 3 = 4 bilik berjajar.
RANGKA = {
    3: [
        ("B4", "kanan hadapan", "timur", "koridor", "bilik"),
        ("B3", "kiri hadapan", "timur", "koridor", "bilik"),
        ("B1", "kanan tengah", "tiada", "koridor", "bilik utama"),
        ("B2", "kiri tengah", "tiada", "koridor", "bilik"),
        ("RT", "hadapan", "timur", "hadapan", "ruang tamu"),
        ("D1", "belakang", "barat", "belakang", "dapur"),
        ("BA1", "belakang", "barat", "dapur", "bilik air"),
    ],
    1: [
        ("B4", "kanan hadapan", "timur", "koridor", "bilik"),
        ("RT", "hadapan", "timur", "hadapan", "ruang tamu"),
        ("B1", "kanan tengah", "tiada", "koridor", "bilik utama"),
        ("B3", "kiri tengah", "tiada", "koridor", "bilik"),
        ("B2", "kiri belakang", "barat", "koridor", "bilik"),
        ("D1", "belakang", "barat", "belakang", "dapur"),
        ("BA1", "belakang", "barat", "dapur", "bilik air"),
        ("AN", "kiri hadapan", "timur", "hadapan", "anjung"),
    ],
    2: [
        ("RT", "hadapan", "timur", "hadapan", "ruang tamu"),
        ("B1", "kanan tengah", "timur", "koridor", "bilik utama"),
        ("B2", "kiri tengah", "tiada", "koridor", "bilik"),
        ("B3", "kanan belakang", "barat", "koridor", "bilik"),
        ("B4", "kiri belakang", "barat", "koridor", "bilik"),
        ("B5", "belakang", "barat", "koridor", "bilik"),
        ("D1", "belakang", "barat", "belakang", "dapur"),
        ("BA1", "belakang", "barat", "dapur", "bilik air"),
    ],
}

PERABOT = {
    "bilik utama": ["katil", "almari kayu"],
    "bilik": ["tilam", "rak"],
    "ruang tamu": ["sofa", "meja kayu", "TV"],
    "dapur": ["dapur", "para periuk"],
    "bilik air": ["pancuran", "kolah"],
    "anjung": ["kerusi rotan", "buaian"],
}


def jana(lk: dict, varian: int, jumlah: int) -> dict | None:
    rangka = RANGKA.get(varian)
    if not rangka:
        return None
    baris = []
    for rid, kedudukan, tingkap, pintu, fungsi in rangka:
        if rid.startswith("B") and rid not in ("BA1",) and rid[1:].isdigit():
            if int(rid[1:]) > jumlah:
                continue
        baris.append({
            "id": rid,
            "fungsi": fungsi,
            "kedudukan": kedudukan,
            "tingkap": None if tingkap == "tiada" else tingkap,
            "pintu": pintu,
            "perabot": PERABOT.get(fungsi, []),
        })
    return {
        "varian_rumah": varian,
        "jumlah_bilik": jumlah,
        "susun_atur": baris,
        "had_akses": None,
    }


def utama() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--semak", action="store_true")
    args = ap.parse_args()
    peta = yaml.safe_load(PETA.read_text(encoding="utf-8"))
    varian_mengikut_lokasi = {
        e["id_lokasi"]: e.get("varian_rumah") for e in peta["rumah_bernama"].values()
    }
    n = 0
    for fail in sorted(DIR.rglob("LOK-*.yaml")):
        d = yaml.safe_load(fail.read_text(encoding="utf-8"))
        lk = d["lokasi"]
        lid = d["id_lokasi"]
        varian = varian_mengikut_lokasi.get(lid) or (lk.get("pelan_lantai") or {}).get("varian_rumah")
        jumlah = lk.get("pelan_lantai", {}).get("jumlah_bilik") or len(lk.get("bilik_dan_penghuni") or [])
        if not varian or not jumlah:
            print(f"{fail.name[:44]:46} LANGKAU (varian={varian}, bilik={jumlah})")
            continue
        pelan = jana(lk, varian, jumlah)
        if not pelan:
            continue
        jika_ada = lk.get("pelan_lantai") or {}
        pelan["had_akses"] = jika_ada.get("had_akses")
        lk["pelan_lantai"] = pelan
        teks = yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=110)
        print(f"{fail.name[:44]:46} varian {varian}, {len(pelan['susun_atur'])} ruang")
        if not args.semak:
            fail.write_text(teks, encoding="utf-8")
            n += 1
    print(f"\n{n} pelan dijana" + (" (semakan sahaja)" if args.semak else ""))
    return 0


if __name__ == "__main__":
    sys.exit(utama())
