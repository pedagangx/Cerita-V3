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
from penyelesai_keadaan import pengetahuan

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


def masa_lerai(nilai: str | None) -> datetime | None:
    """Lerai 'YYYY', 'YYYY-MM', 'YYYY-MM-DD' kepada datetime. None jika gagal."""
    if not nilai:
        return None
    teks = str(nilai).strip()[:10]
    # Panjang sasaran mengikut format, bukan len(corak): "%Y-%m" hanya 5 aksara.
    for corak, panjang in (("%Y-%m-%d", 10), ("%Y-%m", 7), ("%Y", 4)):
        if len(teks) < panjang:
            continue
        try:
            return datetime.strptime(teks[:panjang], corak)
        except ValueError:
            continue
    return None


def _masa_tercapai(diperoleh: str | None, masa_adegan: str | None) -> bool:
    """Benar jika diperoleh sudah berlaku pada masa adegan.

    Jika mana-mana tidak dapat dilerai, anggap tercapai supaya tiada fakta hilang
    secara senyap.
    """
    a = masa_lerai(diperoleh)
    b = masa_lerai(masa_adegan)
    if a is None or b is None:
        return True
    return a <= b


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
            if wid not in pemilik:
                tak.append(teks)
                continue
            status, sebab = pengetahuan(butir, wid, masa)
            if status != "TAHU":
                tak.append(f"{teks} ({sebab})")
                continue
            kapan = (pemilik[wid] or {}).get("diperoleh_pada")
            tahu.append(f"{teks} (diperoleh {kapan})" if kapan else teks)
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
        "objek_seks": (lk.get("prop") or {}).get("intim") or [],
        "ruang_intim": (lk.get("prop") or {}).get("ruang_intim") or lk.get("ruang_intim") or [],
        "prop_cadangan": (lk.get("prop") or {}).get("cadangan") or [],
        "kanun_era": (lk.get("prop") or {}).get("kanun_era"),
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


def peristiwa(masa: str | None, had: int = 3) -> list:
    """Peristiwa tetap yang paling hampir SEBELUM masa adegan."""
    p = AKAR / "02_KANON" / "TAKWIM_KRONOLOGI.yaml"
    if not p.exists() or not masa:
        return []
    hadapan = str(masa)[:10]
    calon = []
    for e in baca(p).get("tetap_peristiwa") or []:
        t = str(e.get("tarikh") or "")
        if len(t) >= 7 and t[:10] <= hadapan:
            calon.append((t, e.get("peristiwa")))
    calon.sort(key=lambda x: x[0])
    return [{"tarikh": t, "peristiwa": v} for t, v in calon[-had:]]


def konflik(masa: str | None) -> list:
    """Kesan pertindihan dan konflik kanun yang menyentuh adegan ini."""
    hasil = []

    # 1. Pencetus bertindih merentas fail lokasi
    peta_pencetus: dict[str, list[str]] = {}
    for f in (AKAR / "02_KANON" / "PANDUAN_LOKASI").rglob("LOK-*.yaml"):
        d = baca(f)
        lk = d.get("lokasi") or {}
        for t in [lk.get("pencetus")] + list(lk.get("nama_lain") or []):
            if t:
                peta_pencetus.setdefault(str(t), []).append(d.get("id_lokasi"))
    for t, ids in peta_pencetus.items():
        unik = sorted({i for i in ids if i})
        if len(unik) > 1:
            hasil.append({"jenis": "PENCETUS_BERTINDIH", "pencetus": t, "lokasi": unik})

    # 2. Watak berkahwin yang dinyatakan belum diputuskan
    for f in (AKAR / "02_KANON" / "PANDUAN_LOKASI").rglob("LOK-*.yaml"):
        d = baca(f)
        lk = d.get("lokasi") or {}
        if lk.get("status_pasangan_dalam_pemetaan", "").startswith("BELUM"):
            hasil.append({"jenis": "PASANGAN_BELUM_DIPUTUSKAN", "lokasi": d.get("id_lokasi")})

    # 3. Tag nama watak dalam fail lokasi yang tidak sepadan mana-mana dosier
    nama_sah = set()
    for f in (AKAR / "02_KANON" / "PANDUAN_WATAK").glob("WATAK-*.yaml"):
        w = baca(f).get("watak") or {}
        penuh = str(w.get("nama_penuh") or "").lower()
        nama_sah.add(penuh)
        nama_sah.add(re.sub(r"[^a-z]", "", penuh))
        nama_sah.update(x for x in re.split(r"[^a-z]+", penuh) if len(x) > 2)
        # panggilan pendek juga sah (Claris untuk Clarissa)
        panggil = w.get("nama_panggilan") or ""
        if isinstance(panggil, str):
            p = panggil.lower()
            nama_sah.add(p)
            nama_sah.update(x for x in re.split(r"[^a-z]+", p) if len(x) > 3)
    nama_sah.add("nekodah")
    nama_sah.add("odah")

    def _padan_tag(tag: str) -> bool:
        """Padan tag dengan nama penuh, panggilan, atau tanpa gelaran."""
        t = tag.lstrip("#")
        if t in nama_sah:
            return True
        # buang gelaran di hadapan: datorazali, datinmariana, drangela, ustazahaminah
        for gelar in ("dato", "datin", "dr", "ustaz", "ustazah", "haji", "hajah", "tok", "pak", "mak", "kak", "abang"):
            if t.startswith(gelar) and len(t) > len(gelar) + 2:
                sisa = t[len(gelar):]
                if sisa in nama_sah:
                    return True
                if any(n.endswith(sisa) or sisa in n for n in nama_sah):
                    return True
        # padanan separa yang munasabah (>=5 huruf)
        if len(t) >= 5 and any(t in n or n in t for n in nama_sah if len(n) >= 4):
            return True
        return False

    for f in (AKAR / "02_KANON" / "PANDUAN_LOKASI").rglob("LOK-*.yaml"):
        d = baca(f)
        akses = (d.get("lokasi") or {}).get("akses") or {}
        if isinstance(akses, list):
            teks_akses = " ".join(str(x) for x in akses).lower()
        else:
            teks_akses = " ".join(
                str(x) for k in ("penuh", "terhad", "dilarang") for x in (akses.get(k) or [])
            ).lower()
        for tag in set(re.findall(r"#([a-z]{4,})", teks_akses)):
            if tag in nama_sah or tag.startswith(("rumah", "bilik", "pasar", "gerai",
                                                  "masjid", "surau", "sekolah", "asrama",
                                                  "estet", "halaman", "belakang", "hotel",
                                                  "panggung", "kuarters", "pangsapuri",
                                                  "perpustakaan", "rambutan", "teres",
                                                  "wayang", "jahitan", "klang", "jiran",
                                                  "awam", "orang", "tetamu", "murid")):
                continue
            if _padan_tag(tag):
                continue
            hasil.append({"jenis": "TAG_TIADA_DOSIER", "fail": f.name, "tag": tag})

    # 4. Umur di luar lingkungan dewasa pada masa adegan
    if masa:
        for f in (AKAR / "02_KANON" / "PANDUAN_WATAK").glob("WATAK-*.yaml"):
            d = baca(f)
            u = umur((d.get("watak") or {}).get("kelahiran_tarikh"), masa)
            if u is not None and u < 18:
                hasil.append({"jenis": "WATAK_BELUM_DEWASA",
                              "id": d.get("id_watak"), "umur": u})
    return hasil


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
        "konflik_dikesan": konflik(masa),
    }
    Path(a.keluaran).write_text(
        yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8"
    )
    print(a.keluaran)
    print(f"watak {len(w)}, benih {len(out['benih_tertangguh'])}, peristiwa {len(out['peristiwa_dunia'])}, lokasi {'ada' if lok else 'TIADA'}")
    return 0


if __name__ == "__main__":
    sys.exit(utama())
