#!/usr/bin/env python3
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from asas_pelaksanaan import PenghuraiArahan
from asas_pelaksanaan import tulis_yaml_secara_atom
import re
import yaml

AKAR = Path(__file__).resolve().parents[1]


def utama():
    penghurai = PenghuraiArahan(description='Cipta artifak bukan canonik tanpa menulis berlebihan')
    penghurai.add_argument('id_dokumen')
    penghurai.add_argument('jenis_artifak')
    penghurai.add_argument('tajuk')
    penghurai.add_argument('--laluan', required=True)
    args = penghurai.parse_args()
    if not re.fullmatch(r"[A-Z0-9][A-Z0-9_-]{2,80}", args.id_dokumen):
        raise SystemExit('id_dokumen mesti menggunakan huruf besar, nombor, garis bawah atau tanda hubung')
    sasaran = AKAR / '07_ARTIFAK' / '00_DRAF_BELUM_DILULUSKAN' / f"{args.id_dokumen}__v001.yaml"
    if sasaran.exists():
        raise SystemExit(f"Melawan untuk menulis berlebihan {sasaran.name}")
    data = {
        'id_dokumen': args.id_dokumen, 'tajuk': args.tajuk, 'jenis_artifak': args.jenis_artifak,
        'versi': 1, "status": 'DRAF', 'kuasa_rujukan': 'DICADANGKAN',
        'masa_dicipta': datetime.now(timezone.utc).isoformat(), 'dicipta_oleh': 'PENGGUNA_DIMINTA_ALAT',
        'gambaran_masukan': {'id_laluan': args.laluan, 'jam_induk': None, 'versi_sumber': []},
        'asal_usul': [], 'kandungan': {}, 'ketidakpastian': [], 'belum_diputuskan_keputusan': [],
        'cadangan_perubahan': [],
        'laporan_pengesah': {
            "status": 'TIDAK_JALANKAN', 'laporan_laluan_fail': None, 'laporan_sha256': None,
            'id_proses': None, 'subjek_sha256': None,
        },
    }
    tulis_yaml_secara_atom(sasaran,data,refuse_overwrite=True)
    print(sasaran.relative_to(AKAR))
    print('Jalankan bina_semula_daftar.py dan menetapkan pengguna eksplisit sebelum semakan mutu.')
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
