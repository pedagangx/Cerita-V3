"""Pukal DIBEKUKAN sehingga pemotongan dibaiki (A14c DISEMBER-PENUNGGU-005-C).

Jangan jalankan mod pukal pada peta v6 sebelum pemotongan dibaiki.
"""
#!/usr/bin/env python3
"""Seragamkan fail lokasi kepada SKEMA_LOKASI_V2.

Menukar blok `gasting` longgar kepada medan berstruktur dan membuang
pengulangan fakta yang sudah ada dalam PETA_PENEMPATAN_FELDA.yaml.

Penggunaan:
    python 11_ALAT/seragam_lokasi.py            # tulis
    python 11_ALAT/seragam_lokasi.py --semak    # lapor sahaja
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
DIR = AKAR / "02_KANON" / "PANDUAN_LOKASI"
PETA = AKAR / "02_KANON" / "PETA_PENEMPATAN_FELDA.yaml"

# Bahagian `gasting` yang dibuang — terbitan, bukan fakta baharu
CORAK_BUANG = re.compile(
    r"^(fasa\s*\d|prolog|selingan|bab\s*\d+\s*[:(]|waktu terbaik|suasana hati dominan|"
    r"perubahan:|inspirasi:|lakukan:|jangan:|privas|tahap risiko|faktor risiko|"
    r"fungsi jalan cerita|fungsi tema|fungsi watak|bezakan)",
    re.I,
)

MEDAN_PINDAH = {
    "privasi": "privasi",
    "era_1996": "era",
    "era": "era",
}


def bersih(teks: str) -> str:
    return re.sub(r"\s+", " ", str(teks)).strip()


def pisah_gasting(baris: list[str]) -> dict:
    """Pecahkan senarai gasting kepada medan berstruktur."""
    hasil = {"risiko_faktor": [], "nota": [], "perwatakan": {}, "buang": []}
    for b in baris:
        t = bersih(b).strip("'\"")
        if not t:
            continue
        if CORAK_BUANG.match(t):
            hasil["buang"].append(t)
            continue
        m = re.match(r"^(Nek Odah|Nazri|Rozita|Habibah|Halimah|Wahida|Suraya|Aminah|Farah|Naimah)\s*:\s*(.+)$", t)
        if m:
            hasil["perwatakan"][m.group(1).lower()] = m.group(2).strip()
            continue
        if re.match(r"^(Faktor risiko|Tahap risiko)", t, re.I):
            hasil["risiko_faktor"].append(re.sub(r"^[^:]+:\s*", "", t))
            continue
        hasil["nota"].append(t)
    return hasil


def _jalan(v):
    """Ambil teks jalan_cerita; terima bentuk teks atau dict lama."""
    if isinstance(v, dict):
        return v.get("jalan_cerita")
    return v


def _prop(lk: dict) -> dict:
    """Kekalkan prop sedia ada; terima nama medan lama sebagai sandaran."""
    sedia = lk.get("prop") or {}
    if not isinstance(sedia, dict):
        sedia = {}
    ada = sedia.get("ada")
    if ada is None:
        ada = lk.get("prop_sedia")
    boleh = sedia.get("boleh_ditambah")
    if boleh is None:
        boleh = lk.get("prop_boleh_ditambah")
    hasil = {"ada": ada or [], "boleh_ditambah": boleh or []}
    if lk.get("ruang_intim"):
        hasil["ruang_intim"] = lk["ruang_intim"]
    # sub-blok v2 yang mungkin sudah ada
    for k in ("intim", "cadangan", "kanun_era", "ruang_intim"):
        if sedia.get(k) not in (None, [], {}):
            hasil[k] = sedia[k]
    return hasil


def _risiko(lk: dict, tahap, faktor_gasting: list[str]):
    """Kekalkan medan risiko_intim sedia ada; faktor gasting hanya pelengkap."""
    lama = lk.get("risiko_intim") or {}
    if not isinstance(lama, dict):
        lama = {}
    faktor = list(lama.get("faktor") or [])
    for f in faktor_gasting:
        if f and f not in faktor:
            faktor.append(f)
    hasil = dict(lama)
    hasil["tahap"] = tahap or lama.get("tahap")
    hasil["faktor"] = faktor
    return hasil if (hasil["tahap"] or faktor) else None


def penukar(fail: Path, peta: dict) -> dict:
    d = yaml.safe_load(fail.read_text(encoding="utf-8"))
    lk = d.get("lokasi") or {}
    g = lk.get("gasting") or []
    pecah = pisah_gasting(g) if isinstance(g, list) else {"risiko_faktor": [], "nota": [], "perwatakan": {}, "buang": []}

    # Lot dari peta kanun
    lot = None
    for lot_id, e in (peta.get("rumah_bernama") or {}).items():
        if e.get("id_lokasi") == d.get("id_lokasi"):
            lot = (lot_id, e)
            break

    pelan = lk.get("pelan_lantai") or {}
    if not pelan and lot:
        pelan = {
            "varian_rumah": lot[1].get("varian_rumah"),
            "jumlah_bilik": lk.get("jumlah_bilik"),
        }

    risiko_intim = lk.get("risiko_intim") or {}
    if isinstance(risiko_intim, dict):
        tahap = risiko_intim.get("tahap")
    else:
        m = re.search(r"privasi[:\s]*(\d+)\s*/\s*10", " ".join(map(str, g)), re.I)
        tahap = "RENDAH" if m and int(m.group(1)) >= 8 else ("TINGGI" if m and int(m.group(1)) <= 3 else None)

    baru = {
        "id_dokumen": d.get("id_dokumen"),
        "id_lokasi": d.get("id_lokasi"),
        "status": d.get("status"),
        "kuasa_rujukan": d.get("kuasa_rujukan", "KANON"),
        "induk": "02_KANON/PANDUAN_LOKASI.yaml",
        "lokasi": {
            "pencetus": lk.get("pencetus"),
            "nama_lain": lk.get("nama_lain") or [],
            "nama_lokasi": lk.get("nama_lokasi") or lk.get("nama"),
            "jenis": lk.get("jenis"),
            "zon": (lk.get("zon") or "").lower() or None,
            "privasi": lk.get("privasi"),
            "era": lk.get("era") or None,
            "penerangan_fizikal": lk.get("penerangan_fizikal") or [],
            "pelan_lantai": pelan or None,
            "prop": _prop(lk),
            "ciri_sensori": lk.get("ciri_sensori") or {},
            "akses": lk.get("akses") or {},
            "pintu_keluar": lk.get("pintu_keluar") or [],
            "ruang_bersebelahan": lk.get("ruang_bersebelahan") or [],
            "pemilik": lk.get("pemilik"),
            "pemetaan_lot": lk.get("pemetaan_lot"),
            "bilik_dan_penghuni": lk.get("bilik_dan_penghuni") or [],
            "garis_pandang": lk.get("garis_pandang"),
            "risiko_intim": _risiko(lk, tahap, pecah["risiko_faktor"]),
            "fungsi_naratif": {
                "jalan_cerita": _jalan(lk.get("fungsi_naratif")),
                "tema": (lk.get("fungsi_naratif") or {}).get("tema")
                if isinstance(lk.get("fungsi_naratif"), dict) else None,
                "per_watak": pecah["perwatakan"],
            } if (lk.get("fungsi_naratif") or pecah["perwatakan"]) else None,
            "nota_penulisan": lk.get("nota_penulisan") or pecah["nota"],
            "sejarah_kenangan": lk.get("sejarah_kenangan") or [],
            "nota_penulisan_jangan": lk.get("nota_penulisan_jangan") or [],
            "status_migrasi": lk.get("status_migrasi"),
        },
    }
    # buang medan null
    lk2 = baru["lokasi"]
    for k in [k for k, v in lk2.items() if v in (None, [], {}, "")]:
        lk2.pop(k)
    return baru


def utama() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--semak", action="store_true")
    ap.add_argument("--hanya", help="satu ID lokasi sahaja, cth LOK-004")
    args = ap.parse_args()

    peta = yaml.safe_load(PETA.read_text(encoding="utf-8")) if PETA.exists() else {}
    diubah = 0
    beza = []
    for fail in sorted(DIR.rglob("LOK-*.yaml")):
        if args.hanya and not fail.name.startswith(args.hanya):
            continue
        asal_teks = fail.read_text(encoding="utf-8")
        asal = len(asal_teks.encode())
        baru = penukar(fail, peta)
        teks = yaml.safe_dump(baru, sort_keys=False, allow_unicode=True, width=110)
        baharu = len(teks.encode())
        tanda = "  (BESAR)" if baharu > asal else ""
        if teks != asal_teks:
            beza.append(fail.name)
        print(f"{fail.name[:46]:48} {asal:>6} -> {baharu:>5}{tanda}")
        # Selalu tulis bila berubah; tiada lagi langkauan senyap kerana saiz.
        if not args.semak and teks != asal_teks:
            fail.write_text(teks, encoding="utf-8")
            diubah += 1
    print(f"\n{diubah} fail ditulis, {len(beza)} berbeza")
    if beza:
        print("Berbeza: " + ", ".join(beza[:10]) + (" ..." if len(beza) > 10 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(utama())
