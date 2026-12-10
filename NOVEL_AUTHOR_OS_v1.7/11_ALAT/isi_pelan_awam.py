#!/usr/bin/env python3
"""Isi pelan ruang dan objek untuk lokasi awam.

Tempat awam tetap boleh menjadi lokasi intim; yang berbeza ialah risiko
penemuan, bukan ketiadaan objek.
"""
from __future__ import annotations

from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
DIR = AKAR / "02_KANON" / "PANDUAN_LOKASI"

DATA = {
    "LOK-004": dict(
        privasi=1,
        ruang=[("G1", "lorong gerai", "tengah", "terbuka", "lorong", ["gerai kayu", "kanopi terpal"]),
               ("G2", "gerai ikan", "hujung", "terbuka", "lorong", ["tong ikan", "timbang", "pisau"]),
               ("G3", "kawasan parkir", "belakang", "terbuka", "pintu belakang", ["lori ikan"])],
        prop=[("kanopi terpal", "lorong", "naung"), ("tong ikan", "G2", "simpan hasil"), ("timbang", "G2", "transaksi")],
        seks=[("stor gerai", "belakang", "ruang tertutup sementara", "sempit, gelap"), ("lorong sisi", "G1", "berdiri", "sempit, laluan orang")],
        cadang=["tikar", "guni", "tuala"],
        risiko="Awam sepenuhnya; jiran nampak dan dengar; bau ikan; lorong sempit",
        tahap="TINGGI",
        nampak=["lorong gerai dari jalan", "kawasan parkir"],
        tak=["belakang kanopi dari lorong"],
    ),
    "LOK-005": dict(
        privasi=5,
        ruang=[("RS", "ruang solat", "tengah", "tingkap tinggi", "hadapan", ["tikar getah", "mimbar", "rehal"]),
               ("TW", "tempat wuduk", "sisi", "terbuka", "pintu sisi", ["paip", "simen"]),
               ("HL", "halaman", "hadapan", "terbuka", "pintu hadapan", ["pokok ketapang", "kerusi batu"])],
        prop=[("sejadah", "RS", "solat"), ("telekung", "rak", "solat wanita"), ("Quran", "rehal", "bacaan")],
        seks=[("sejadah", "RS", "alas", "nipis, lantai simen sejuk"), ("bilik air wuduk", "TW", "ruang basah", "sempit, licin")],
        cadang=["tuala", "selimut nipis"],
        risiko="Suci — perlu wuduk; azan boleh memutuskan; jemaah subuh; pintu tidak berkunci",
        tahap="TINGGI",
        nampak=["halaman dari jalan", "ruang solat dari pintu"],
        tak=["belakang mimbar"],
    ),
    "LOK-021": dict(
        privasi=4,
        ruang=[("BS", "bilik sakit", "Blok A", "tingkap", "boleh dikunci", ["katil", "langsir pemisah"]),
               ("BP", "bilik persalinan sukan", "Blok C", "tinggi", "selak", ["bangku", "penyangkut"]),
               ("ST", "stor sukan", "Blok C", "tiada", "berkunci", ["rak", "peralatan"]),
               ("SA", "stor am bawah tangga", "Blok B", "tiada", "selak longgar", ["kotak"]),
               ("PR", "perpustakaan", "Blok C", "tingkap", "pintu", ["rak buku", "meja"]),
               ("BG", "bilik guru", "Blok A atas", "kaca", "berkunci", ["meja", "kerusi"])],
        prop=[("langsir pemisah", "BS", "privasi"), ("bangku", "BP", "duduk dan sandar"), ("katil bilik sakit", "BS", "baring")],
        seks=[("katil bilik sakit", "BS", "tapak", "single, tinggi"), ("bangku persalinan", "BP", "duduk", "keras, sempit"), ("lantai stor", "SA", "berdiri atau alas", "simen, berhabuk")],
        cadang=["tuala", "selimut", "tikar"],
        risiko="Sunyi selepas waktu sekolah; pos pengawal di depan; pagar belakang sering tidak berkunci; bilik berkunci perlu kunci",
        tahap="SEDERHANA",
        nampak=["koridor dari pintu bilik", "padang dari tingkap"],
        tak=["isi stor dari luar"],
    ),
    "LOK-023": dict(
        privasi=3,
        ruang=[("PH", "ruang penonton", "tengah", "tiada", "pintu depan", ["kerusi kayu berlapik"]),
               ("BR", "baris belakang", "belakang", "tiada", "lorong", ["kerusi gelap"]),
               ("BL", "bilik projektor", "atas", "kecil", "tangga", ["projektor 35mm"]),
               ("BC", "bilik air dan belakang", "belakang", "tiada", "pintu belakang", ["sinki"])],
        prop=[("kerusi berlapik", "PH", "duduk"), ("kipas berdiri", "lorong", "sejuk dan bunyi"), ("selimut sewa", "kaunter", "hangat")],
        seks=[("kerusi baris belakang", "BR", "duduk gelap", "sempit, lengan tetap"), ("bilik air belakang", "BC", "berdiri", "sempit")],
        cadang=["selimut", "tuala"],
        risiko="Gelap tetapi ada penonton lain; kipas dan projektor menutup bunyi; lorong orang lalu",
        tahap="SEDERHANA",
        nampak=["skrin dari semua baris", "pintu dari lorong"],
        tak=["baris belakang dari pintu masuk"],
    ),
    "LOK-010": dict(
        privasi=7,
        ruang=[("HB", "halaman belakang", "belakang rumah", "terbuka", "pintu dapur", []),
               ("RB", "bawah pokok rambutan", "sudut", "rimbun", "tiada", ["dahan rendah"]),
               ("PG", "pagar kayu sisi", "sisi", "terbuka", "gerbang", ["pagar rendah"])],
        prop=[("pokok rambutan", "RB", "naung dan tutup pandangan"), ("tali baju", "HB", "kain kering"), ("pagar kayu", "PG", "sempadan")],
        seks=[("bawah pokok rambutan", "RB", "berdiri atau bersandar", "dahan rendah, akar"), ("tikar halaman", "HB", "alas", "tanah lembap")],
        cadang=["tikar", "kain", "tuala"],
        risiko="Luar terbuka; pagar rendah tidak menghalang pandangan; jiran boleh lalu; tanah lembap",
        tahap="SEDERHANA",
        nampak=["halaman jiran dari pagar", "lorong sisi"],
        tak=["belakang pokok dari pintu dapur"],
    ),
}


def utama() -> int:
    n = 0
    for fail in sorted(DIR.rglob("LOK-*.yaml")):
        lid = fail.name[:7]
        if lid not in DATA:
            continue
        d = DATA[lid]
        doc = yaml.safe_load(fail.read_text(encoding="utf-8"))
        lk = doc["lokasi"]
        lk["privasi"] = d["privasi"]
        lk["pelan_lantai"] = {
            "susun_atur": [
                {"id": r[0], "fungsi": r[1], "kedudukan": r[2],
                 "tingkap": None if r[3] in ("tiada", "terbuka") else r[3],
                 "pintu": r[4], "perabot": r[5]}
                for r in d["ruang"]
            ],
            "had_akses": None,
        }
        lk["prop"] = {
            "ada": [{"nama": p[0], "simpan": p[1], "guna": p[2]} for p in d["prop"]],
            "boleh_ditambah": d["cadang"],
        }
        lk["objek_seks"] = {
            "sedia": [{"nama": s[0], "simpan": s[1], "fungsi": s[2], "had": s[3]} for s in d["seks"]],
            "cadangan": d["cadang"],
            "risiko_utama": d["risiko"],
        }
        lk["risiko_intim"] = {"tahap": d["tahap"], "faktor": [x.strip() for x in d["risiko"].split(";")]}
        lk["garis_pandang"] = {"nampak": d["nampak"], "tidak_nampak": d["tak"]}
        fail.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
        print(f"{lid}  {len(d['ruang'])} ruang, {len(d['seks'])} objek seks")
        n += 1
    print(f"\n{n} fail dikemas")
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
