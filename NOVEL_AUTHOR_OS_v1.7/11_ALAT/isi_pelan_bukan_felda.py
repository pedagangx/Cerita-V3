#!/usr/bin/env python3
"""Isi pelan lantai dan objek seks untuk lokasi bukan-Felda.

Rangka ditulis sekali di sini; setiap rumah menggunakan rangka yang munasabah
dengan data fizikal sedia ada. Jalankan sekali sahaja.
"""
from __future__ import annotations

from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
DIR = AKAR / "02_KANON" / "PANDUAN_LOKASI"

# privasi, penerangan bilik [(id, fungsi, kedudukan, tingkap, pintu, perabot)], prop, objek seks, risiko, tahap
DATA = {
    "LOK-008": dict(
        privasi=6,
        bilik=[
            ("RT", "ruang tamu", "hadapan", "depan", "hadapan", ["sofa", "meja"]),
            ("D1", "dapur", "belakang", "belakang", "belakang", ["dapur", "meja makan"]),
            ("B1", "bilik utama", "kanan", "tiada", "koridor", ["katil single", "almari"]),
            ("BA1", "bilik air", "belakang", "tiada", "dapur", ["pancuran", "kolah"]),
        ],
        prop=[("cerek", "dapur", "jamu"), ("buku sekolah", "meja", "penanda guru"), ("tuala", "bilik air", "mandi")],
        seks=[("katil single", "B1", "tapak sempit", "single, berkeriut"), ("tikar", "ruang tamu", "alas lantai", "nipis")],
        cadang=["bantal tambahan", "selimut lipat"],
        risiko="Kuarters berkembar — guru sebelah boleh nampak; jauh dari pekan; tiada saksi melainkan jiran guru",
        tahap="SEDERHANA",
        nampak=["laluan depan kuarters", "halaman sawah"],
        tak=["isi bilik dari ruang tamu"],
    ),
    "LOK-011": dict(
        privasi=8,
        bilik=[
            ("RT", "ruang tamu", "hadapan", "depan", "hadapan", ["sofa mewah", "meja marmar"]),
            ("B1", "bilik utama", "atas", "depan", "koridor", ["katil king", "almari besar"]),
            ("B2", "bilik", "atas", "depan", "koridor", ["katil queen", "almari"]),
            ("B3", "bilik", "atas", "belakang", "koridor", ["katil single"]),
            ("D1", "dapur", "belakang", "belakang", "belakang", ["dapur", "pulau meja"]),
            ("BA1", "bilik air", "atas", "tiada", "koridor", ["tab mandi", "pancuran"]),
        ],
        prop=[("kamera keselamatan", "pagar", "pemantauan"), ("TV besar", "ruang tamu", "status"), ("peti sejuk dua pintu", "dapur", "kemewahan")],
        seks=[("katil king", "B1", "tapak luas", "spring lembut"), ("sofa mewah", "ruang tamu", "ruang alternatif", "luas, rendah"), ("tab mandi", "BA1", "rendam", "licin bila basah")],
        cadang=["robe mandi", "selimut tebal", "bantal satin"],
        risiko="Kamera pagar; ibu bapa di rumah; pembantu rumah; kawasan elit bermata",
        tahap="SEDERHANA",
        nampak=["pagar dan laluan masuk dari kamera", "taman depan"],
        tak=["isi bilik atas dari ruang tamu"],
    ),
    "LOK-012": dict(
        privasi=7,
        bilik=[
            ("RT", "ruang tamu", "bawah hadapan", "depan", "hadapan", ["sofa kulit", "permaidani"]),
            ("D1", "dapur", "bawah belakang", "belakang", "belakang", ["dapur", "meja"]),
            ("B1", "bilik utama", "atas hadapan", "jalan", "koridor", ["katil besar", "almari"]),
            ("BA1", "bilik air", "atas", "tiada", "dalam bilik", ["tab mandi", "pancuran"]),
        ],
        prop=[("permaidani tebal", "ruang tamu", "penebat bunyi"), ("cermin", "bilik air", "pandang"), ("teko", "dapur", "jamu")],
        seks=[("katil besar", "B1", "tapak utama", "cadar putih, spring"), ("permaidani", "ruang tamu", "alas lantai", "tebal, kesat"), ("tab mandi", "BA1", "rendam", "dalam, licin")],
        cadang=["tuala besar", "selimut", "bantal tambahan"],
        risiko="Tuan rumah di lantai bawah; dinding lama; jalan senyap tetapi berhampiran kampus",
        tahap="SEDERHANA",
        nampak=["jalan senyap dari bilik atas", "taman kecil"],
        tak=["lantai bawah dari bilik atas"],
    ),
    "LOK-013": dict(
        privasi=4,
        bilik=[
            ("RT", "ruang bersama", "kongruen", "tingkap besar", "koridor", ["sofa", "meja"]),
            ("B1", "bilik", "unit", "tingkap", "pintu", ["katil bujang 91x190", "meja", "almari"]),
            ("BA1", "bilik air ensuite", "unit", "tiada", "dalam bilik", ["pancuran", "cucibasin"]),
            ("D1", "dapur kongsi", "kongruen", "tiada", "koridor", ["dapur", "meja"]),
        ],
        prop=[("meja belajar", "B1", "ruang kerja"), ("cucibasin", "BA1", "rutin"), ("komputer riba", "B1", "komunikasi")],
        seks=[("katil bujang", "B1", "tapak sempit", "single, spring bunyi"), ("lantai", "B1", "ruang tambahan", "keras")],
        cadang=["bantal", "tuala", "selimut nipis"],
        risiko="Asrama 769 bilik; jiran sebelah dinding nipis; kunci kad; bunyi koridor",
        tahap="TINGGI",
        nampak=["koridor dari pintu", "tingkap ke luar"],
        tak=["lorong dalam bangunan lain"],
    ),
    "LOK-015": dict(
        privasi=4,
        bilik=[
            ("B1", "bilik", "unit", "tingkap", "pintu", ["katil bujang", "meja", "almari"]),
            ("BA1", "bilik air ensuite", "unit", "tiada", "dalam bilik", ["pancuran", "cucibasin"]),
        ],
        prop=[("meja", "B1", "ruang kerja"), ("rak", "B1", "simpanan")],
        seks=[("katil bujang", "B1", "tapak sempit", "single"), ("lantai", "B1", "alas", "keras")],
        cadang=["bantal", "tuala"],
        risiko="Bangunan sama LOK-013; jiran; koridor awam",
        tahap="TINGGI",
        nampak=["koridor dari pintu"],
        tak=["bilik lain"],
    ),
    "LOK-016": dict(
        privasi=4,
        bilik=[
            ("B1", "bilik", "unit", "tingkap", "pintu", ["katil bujang", "meja belajar", "rak buku"]),
            ("BA1", "bilik air kongsi", "luar", "tiada", "koridor", ["pancuran"]),
        ],
        prop=[("komputer riba", "meja", "kerja"), ("buku dan nota", "meja", "penanda pelajar"), ("cadar murah", "katil", "rutin")],
        seks=[("katil bujang", "B1", "tapak sempit", "tilam nipis, spring bunyi"), ("lantai", "B1", "alas", "keras")],
        cadang=["bantal", "tuala", "selimut"],
        risiko="Bilik ~10 m2; jiran dinding; bilik air kongsi",
        tahap="TINGGI",
        nampak=["pintu dan koridor"],
        tak=["bilik lain"],
    ),
    "LOK-018": dict(
        privasi=9,
        bilik=[
            ("RT", "ruang tamu", "bawah hadapan", "tinggi", "hadapan", ["sofa antik", "perapian"]),
            ("B1", "bilik utama", "atas", "taman", "koridor", ["katil empat tiang", "almari antik"]),
            ("B2", "bilik", "atas", "taman", "koridor", ["katil queen"]),
            ("B3", "bilik", "atas", "belakang", "koridor", ["katil single"]),
            ("D1", "dapur", "bawah belakang", "belakang", "belakang", ["dapur besar", "meja panjang"]),
            ("BA1", "bilik air", "atas", "tiada", "koridor", ["tab mandi berkaki", "pancuran"]),
        ],
        prop=[("perapian", "ruang tamu", "haba dan cahaya"), ("tangga kayu", "tengah", "bunyi"), ("tab mandi berkaki", "BA1", "rendam")],
        seks=[("katil empat tiang", "B1", "tapak utama", "tinggi, tirai katil"), ("permaidani", "ruang tamu", "alas", "tebal"), ("tab mandi", "BA1", "rendam", "logam, licin")],
        cadang=["selimut bulu", "lilin", "robe"],
        risiko="Estet besar — bunyi bergema; tangga berbunyi; keluarga lain boleh ada; jauh dari bantuan",
        tahap="RENDAH",
        nampak=["taman dan laluan kerikil", "laluan masuk"],
        tak=["bilik atas dari ruang tamu"],
    ),
    "LOK-020": dict(
        privasi=6,
        bilik=[
            ("JD", "ruang jahitan", "bawah hadapan", "jalan", "hadapan", ["meja jahit Singer", "mesin overlock", "manekin"]),
            ("RT", "ruang tamu", "bawah tengah", "tiada", "koridor", ["sofa tebal", "TV"]),
            ("B1", "bilik utama", "atas", "jalan", "koridor", ["katil queen", "almari"]),
            ("B2", "bilik", "atas", "belakang", "koridor", ["katil single"]),
            ("D1", "dapur", "bawah belakang", "belakang", "belakang", ["dapur", "meja bulat"]),
            ("BA1", "bilik air", "atas", "tiada", "koridor", ["pancuran", "kolah"]),
        ],
        prop=[("mesin jahit", "JD", "bunyi dan kerja"), ("langsir kain", "RT", "privasi berlapis"), ("cermin penuh badan", "JD", "pandang diri"), ("manekin", "JD", "bentuk badan")],
        seks=[("katil queen", "B1", "tapak utama", "spring"), ("sofa tebal", "RT", "alternatif", "tebal, rendah"), ("langsir kain", "RT", "privasi", "boleh ditarik")],
        cadang=["kain batik", "bantal", "selimut"],
        risiko="Kedai jahitan di depan — pelanggan boleh datang; langsir berlapis tetapi nipis; jalan utama",
        tahap="SEDERHANA",
        nampak=["jalan utama dari JD", "laluan masuk"],
        tak=["bilik atas dari RT"],
    ),
    "LOK-026": dict(
        privasi=5,
        bilik=[
            ("B1", "bilik hotel", "unit", "tingkap", "pintu", ["katil queen", "meja kecil", "TV"]),
            ("BA1", "bilik air", "unit", "tiada", "dalam bilik", ["pancuran", "mangkuk tandas"]),
        ],
        prop=[("TV", "B1", "bunyi latar"), ("cerek", "meja", "jamu"), ("tuala hotel", "BA1", "rutin")],
        seks=[("katil queen", "B1", "tapak", "spring hotel"), ("lantai", "B1", "alas", "jubin sejuk")],
        cadang=["tuala tambahan", "selimut"],
        risiko="Hotel 2 bintang — dinding nipis; koridor lalu; resepsi bawah; bilik berkunci kad",
        tahap="SEDERHANA",
        nampak=["koridor dari pintu"],
        tak=["bilik jiran"],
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
            "jumlah_bilik": sum(1 for b in d["bilik"] if b[1].startswith("bilik")),
            "susun_atur": [
                {"id": b[0], "fungsi": b[1], "kedudukan": b[2],
                 "tingkap": None if b[3] == "tiada" else b[3],
                 "pintu": b[4], "perabot": b[5]}
                for b in d["bilik"]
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
        print(f"{lid}  pelan {len(d['bilik'])} ruang, prop {len(d['prop'])}, seks {len(d['seks'])}")
        n += 1
    print(f"\n{n} fail dikemas")
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
