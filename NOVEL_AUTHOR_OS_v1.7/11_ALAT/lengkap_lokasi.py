#!/usr/bin/env python3
"""Lengkapkan jurang skema v2: objek seks rumah Felda dan 3 lokasi sisa."""
from __future__ import annotations

from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
DIR = AKAR / "02_KANON" / "PANDUAN_LOKASI"

SEKS = {
    "LOK-001": [
        ("tilam", "B2 dan B3", "tapak utama", "nipis, papan berderak"),
        ("kain batik", "almari", "penutup dan alas", "pendek, mudah terheret"),
        ("minyak urut", "rak dapur", "pelincir dan wangian", "melekit, perlu dilap"),
    ],
    "LOK-002": [
        ("katil queen", "B1", "tapak utama", "spring, berkeriut"),
        ("tikar", "ruang tamu", "alas lantai", "nipis"),
        ("kain batik", "almari", "penutup", "pendek"),
    ],
    "LOK-003": [
        ("katil", "B1", "tapak utama", "single, rendah"),
        ("sejadah", "almari", "alas", "nipis"),
        ("kain sembahyang", "almari", "penutup", "labuh"),
    ],
    "LOK-006": [
        ("katil queen", "B1", "tapak utama", "spring"),
        ("tikar mengkuang", "ruang tamu", "alas", "kesat"),
        ("tuala", "bilik air", "lap", "kecil"),
    ],
    "LOK-007": [
        ("katil queen", "B1", "tapak utama", "spring, bunyi"),
        ("tikar", "B3", "alas", "nipis"),
        ("tuala", "bilik air", "lap", "kecil"),
    ],
    "LOK-009": [
        ("katil", "B1", "tapak utama", "single, rendah"),
        ("tikar", "ruang tamu", "alas", "nipis"),
        ("kain batik", "almari", "penutup", "pendek"),
    ],
}

SISA = {
    "LOK-022": dict(
        privasi=1,
        ruang=[("TAPAK", "tapak pasar terbuka", "tengah", "terbuka", "jalan utama", ["gerai kekal", "bumbung zink"]),
               ("IKAN", "barisan gerai ikan", "hujung", "terbuka", "lorong", ["bekas air", "longkang"]),
               ("PARKIR", "kawasan lori", "belakang", "terbuka", "pintu belakang", ["lori"]),
               ("STOR", "stor gerai", "belakang", "tiada", "pintu", ["guni", "kotak"])],
        prop=[("dacing", "IKAN", "timbang"), ("papan pemotong", "IKAN", "kerja"), ("guni", "STOR", "lapik")],
        seks=[("stor gerai", "STOR", "ruang tertutup", "sempit, berbau"), ("belakang lori", "PARKIR", "berdiri", "terbuka")],
        cadang=["tikar", "guni", "tuala"],
        risiko="Awam; subuh hingga tengah hari; jiran nampak; bau kuat",
        tahap="TINGGI",
        nampak=["seluruh tapak dari jalan", "barisan ikan"],
        tak=["dalam stor dari luar"],
    ),
    "LOK-014": dict(
        privasi=4,
        ruang=[("B1", "bilik asrama", "unit", "tingkap", "pintu", ["katil bujang", "meja", "almari"]),
               ("BA1", "bilik air kongsi", "koridor", "tiada", "koridor", ["pancuran"]),
               ("RT", "ruang bersama", "bawah", "tingkap besar", "pintu utama", ["sofa", "meja"]),
               ("DK", "dapur kongsi", "bawah", "tiada", "koridor", ["dapur", "meja"])],
        prop=[("meja belajar", "B1", "kerja"), ("komputer riba", "B1", "komunikasi")],
        seks=[("katil bujang", "B1", "tapak sempit", "single"), ("lantai", "B1", "alas", "keras")],
        cadang=["bantal", "tuala"],
        risiko="850 pelajar; koridor sibuk; dinding nipis",
        tahap="TINGGI",
        nampak=["koridor dari pintu"],
        tak=["bilik lain"],
    ),
    "LOK-017": dict(
        privasi=3,
        ruang=[("RAK", "lorong rak buku", "tengah", "tinggi", "lorong", ["rak logam"]),
               ("MEJA", "meja belajar", "sisi", "tingkap", "lorong", ["meja panjang", "kerusi"]),
               ("KAREL", "karel individu", "belakang", "tiada", "pintu", ["meja", "kerusi"])],
        prop=[("rak buku", "RAK", "tutup pandangan"), ("meja panjang", "MEJA", "kerja")],
        seks=[("karel individu", "KAREL", "ruang separa tertutup", "sempit, meja keras"), ("lorong rak", "RAK", "berdiri", "laluan orang")],
        cadang=["tuala", "selimut nipis"],
        risiko="Semi-awam; pelajar lain; CCTV; bunyi bergema",
        tahap="SEDERHANA",
        nampak=["lorong utama dari pintu", "meja dari tingkap"],
        tak=["belakang rak"],
    ),
}


def utama() -> int:
    n = 0
    for fail in sorted(DIR.rglob("LOK-*.yaml")):
        lid = fail.name[:7]
        doc = yaml.safe_load(fail.read_text(encoding="utf-8"))
        lk = doc["lokasi"]
        ubah = False
        if lid in SEKS and not lk.get("objek_seks", {}).get("sedia"):
            lk["objek_seks"] = {
                "sedia": [{"nama": s[0], "simpan": s[1], "fungsi": s[2], "had": s[3]} for s in SEKS[lid]],
                "cadangan": ["bantal tambahan", "selimut", "tuala bersih"],
                "risiko_utama": None,
            }
            ubah = True
        if lid in SISA:
            d = SISA[lid]
            lk["privasi"] = d["privasi"]
            lk["pelan_lantai"] = {
                "susun_atur": [{"id": r[0], "fungsi": r[1], "kedudukan": r[2],
                                "tingkap": None if r[3] in ("tiada", "terbuka") else r[3],
                                "pintu": r[4], "perabot": r[5]} for r in d["ruang"]],
                "had_akses": None,
            }
            lk["prop"] = {"ada": [{"nama": p[0], "simpan": p[1], "guna": p[2]} for p in d["prop"]],
                          "boleh_ditambah": d["cadang"]}
            lk["objek_seks"] = {"sedia": [{"nama": s[0], "simpan": s[1], "fungsi": s[2], "had": s[3]} for s in d["seks"]],
                                "cadangan": d["cadang"], "risiko_utama": d["risiko"]}
            lk["risiko_intim"] = {"tahap": d["tahap"], "faktor": [x.strip() for x in d["risiko"].split(";")]}
            lk["garis_pandang"] = {"nampak": d["nampak"], "tidak_nampak": d["tak"]}
            ubah = True
        # risiko_intim untuk rumah Felda yang belum ada
        if lid in SEKS and not lk.get("risiko_intim"):
            lk["garis_pandang"] = lk.get("garis_pandang") or {"nampak": [], "tidak_nampak": []}
            lk["risiko_intim"] = {"tahap": "SEDERHANA", "faktor": ["rumah jiran berdekatan", "bunyi papan"]}
            ubah = True
        # pelengkap medan wajib
        if not lk.get("ruang_bersebelahan"):
            lk["ruang_bersebelahan"] = []
            ubah = True
        if not lk.get("fungsi_naratif"):
            lk["fungsi_naratif"] = {"jalan_cerita": None, "tema": None, "per_watak": {}}
            ubah = True
        if ubah:
            fail.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
            print(lid)
            n += 1
    print(f"\n{n} fail dilengkapkan")
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
