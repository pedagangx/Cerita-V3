#!/usr/bin/env python3
"""Jana semula medan alias `gasting` daripada medan berstruktur v2.

`gasting` dikekalkan sebagai alias rujukan pantas untuk pembaca manusia dan
semakan silang. Ia terbitan, bukan sumber utama — jangan sunting terus.
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

AKAR = Path(__file__).resolve().parents[1]
DIR = AKAR / "02_KANON" / "PANDUAN_LOKASI"


class Dumper(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


def jana(lk: dict) -> list[str]:
    baris: list[str] = []
    r = lk.get("risiko_intim") or {}
    if r.get("tahap"):
        baris.append(f"Tahap risiko: {r['tahap']}")
    for f in r.get("faktor") or []:
        baris.append(f"Faktor risiko: {f}")
    for k, v in (lk.get("fungsi_naratif") or {}).get("per_watak", {}).items():
        baris.append(f"{k.title()}: {v}")
    fn = lk.get("fungsi_naratif") or {}
    if fn.get("jalan_cerita"):
        baris.append(f"Fungsi jalan cerita: {fn['jalan_cerita']}")
    if fn.get("tema"):
        baris.append(f"Fungsi tema: {fn['tema']}")
    baris.extend((lk.get("ciri_sensori") or {}).get("rasa") or [])
    baris.extend(lk.get("nota_penulisan") or [])
    return baris


def utama() -> int:
    n = 0
    for f in sorted(DIR.rglob("LOK-*.yaml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        lk = d["lokasi"]
        g = jana(lk)
        if not g:
            continue
        # letak selepas objek_seks supaya berkumpulan dengan bahan adegan
        lk2 = {}
        for k, v in lk.items():
            if k == "gasting":
                continue
            lk2[k] = v
            if k == "objek_seks":
                lk2["gasting_alias"] = g
        d["lokasi"] = lk2
        f.write_text(
            yaml.dump(d, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=110),
            encoding="utf-8",
            newline="",
        )
        n += 1
    print(f"{n} fail ditambah gasting_alias")
    return 0


if __name__ == "__main__":
    sys.exit(utama())
