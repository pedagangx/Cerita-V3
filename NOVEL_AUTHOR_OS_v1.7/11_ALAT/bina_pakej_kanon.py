#!/usr/bin/env python3
"""Bina pakej rujukan kanon untuk satu adegan.

Mengumpul watak (umur pada masa adegan, suara, pengetahuan), lokasi (risiko,
prop, objek seks), benih tertangguh, peristiwa dunia dan keadaan masa — supaya
semakan tidak bergantung pada ingatan perbualan.

Penggunaan:
    python 11_ALAT/bina_pakej_kanon.py <permintaan.yaml> --keluaran <keluaran.yaml>
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
CERTA = AKAR.parent / "Cerita"


def baca(p):
    return yaml.safe_load(Path(p).read_text(encoding="utf-8"))


def umur(lahir: str | None, pada: str | None) -> int | None:
    if not lahir or not pada:
        return None
    try:
        l = date.fromisoformat(str(lahir)[:10])
        a = datetime.fromisoformat(pada).date()
    except ValueError:
        return None
    return a.year - l.year - ((a.month, a.day) < (l.month, l.day))


def watak(wid: str, masa: str | None, peranan: str) -> dict | None:
    p = AKAR / "02_KANON" / "PANDUAN_WATAK" / f"{wid}.yaml"
    if not p.exists():
        k = list((AKAR / "02_KANON" / "PANDUAN_WATAK").glob(f"{wid}_*.yaml"))
        if not k:
            return None
        p = k[0]
    d = baca(p)
    w = d.get("watak") or {}
    tahu, tak = [], []
    mk = AKAR / "05_KEADAAN" / "MATRIKS_PENGETAHUAN.yaml"
    if mk.exists():
        for fakta, butir in (baca(mk).get("fakta") or {}).items():
            teks = (butir or {}).get("fakta") or fakta
            pemilik = (butir or {}).get("knowers") or {}
            if wid in pemilik:
                kapan = (pemilik[wid] or {}).get("diperoleh_pada")
                tahu.append(f"{teks} (diperoleh {kapan})" if kapan else teks)
            else:
                tak.append(teks)
    return {
        "id": wid,
        "nama": w.get("nama_penuh"),
        "umur_pada_adegan": umur(w.get("kelahiran_tarikh"), masa),
        "hari_lahir": w.get("kelahiran_tarikh"),
        "peranan_dalam_adegan": peranan,
        "suara": w.get("suara_penanda"),
        "profil_dialek": w.get("profil_dialek"),
        "status_hubungan": w.get("status_hubungan"),
        "pengetahuan_pada_masa": tahu,
        "tidak_tahu": tak,
    }


def lokasi(lid: str) -> dict | None:
    k = list((AKAR / "02_KANON" / "PANDUAN_LOKASI").rglob(f"{lid}_*.yaml"))
    if not k:
        return None
    lk = (baca(k[0]).get("lokasi") or {})
    return {
        "id": lid,
        "nama": lk.get("nama_lokasi"),
        "privasi": lk.get("privasi"),
        "risiko_intim": lk.get("risiko_intim"),
        "prop_sedia": [x.get("nama") for x in (lk.get("prop") or {}).get("ada") or []],
        "objek_seks": [x.get("nama") for x in (lk.get("objek_seks") or {}).get("sedia") or []],
        "garis_pandang": lk.get("garis_pandang"),
    }


def benih(had: int = 12) -> list:
    p = CERTA / "02_dinamik" / "seed-tracker.md"
    if not p.exists():
        return []
    hasil = []
    for baris in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(S\d+)\s*\|\s*([^|]+)\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]+)\|", baris)
        if not m:
            continue
        status = m.group(6).strip().upper()
        if status.startswith("SELESAI"):
            continue
        hasil.append({
            "id": m.group(1),
            "benih": m.group(2).strip(),
            "status": status,
            "tindakan_disarankan": "tuntun" if status == "DIAKUI" else "akui",
        })
    return hasil[:had]


def peristiwa(masa: str | None) -> list:
    p = AKAR / "02_KANON" / "TAKWIM_KRONOLOGI.yaml"
    if not p.exists() or not masa:
        return []
    hasil = []
    for e in baca(p).get("tetap_peristiwa") or []:
        t = str(e.get("tarikh") or "")
        if t and t[:7] <= str(masa)[:7]:
            hasil.append({"tarikh": t, "peristiwa": e.get("peristiwa")})
    return hasil[-6:]


def utama() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("permintaan")
    ap.add_argument("--keluaran", required=True)
    a = ap.parse_args()

    req = baca(AKAR / a.permintaan)
    tugas = req.get("tugas") or {}
    masa = tugas.get("masa")
    pov = tugas.get("pov")

    w = []
    for wid in tugas.get("id_watak") or []:
        peranan = "pov" if wid == pov else "peserta"
        x = watak(wid, masa, peranan)
        if x:
            w.append(x)

    lok = None
    for f in (req.get("pemilih_sumber") or {}):
        m = re.search(r"(LOK-\d+)", f)
        if m:
            lok = lokasi(m.group(1))
            break

    jam = {}
    jp = AKAR / "05_KEADAAN" / "JAM_INDUK.yaml"
    if jp.exists():
        j = baca(jp)
        jam = {"jam_cerita": j.get("kanonik_datetime"), "musim": j.get("id_musim"), "cuaca": j.get("id_cuaca_gambaran_semasa")}

    out = {
        "id_dokumen": "PAKEJ-KANON-" + str(tugas.get("id_tugas") or "tanpa-id"),
        "adegan": {
            "id_bab": tugas.get("id_bab"),
            "id_adegan": tugas.get("id_adegan"),
            "masa": masa,
            "pov": pov,
        },
        "watak": w,
        "lokasi": lok,
        "benih_tertangguh": benih(),
        "peristiwa_dunia": peristiwa(masa),
        "keadaan_masa": jam,
    }
    Path(a.keluaran).write_text(
        yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8"
    )
    print(a.keluaran)
    print(f"watak {len(w)}, benih {len(out['benih_tertangguh'])}, peristiwa {len(out['peristiwa_dunia'])}, lokasi {'ada' if lok else 'TIADA'}")
    return 0


if __name__ == "__main__":
    sys.exit(utama())
