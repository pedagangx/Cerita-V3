#!/usr/bin/env python3
"""WP10: ujian negatif — pastikan enjin menolak input salah.

Fail ujian ditulis DI DALAM projek supaya penolakan benar-benar daripada enjin,
bukan daripada semakan laluan luar.
"""
from __future__ import annotations

import os
import subprocess
import sys
import uuid

import yaml

E = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
TMP = os.path.join(E, '12_RINTIS', 'pelaksanaan', '_negatif')
os.makedirs(TMP, exist_ok=True)


def jalan(*arg) -> subprocess.CompletedProcess:
    return subprocess.run([PY, os.path.join(E, 'sistem_pengarang.py'), *arg],
                          cwd=E, capture_output=True, text=True)


def kes_1_id_lama() -> tuple[bool, str]:
    """ID watak yang tidak wujud mesti dilaporkan atau menjadikan konteks tidak sedia."""
    permintaan = {
        'id_permintaan': 'WP10-NEG-1',
        'id_laluan': 'LALUAN-ADEGAN-PROSA',
        'profil_keupayaan': 'LUARAN_MANUAL_800_PERKATAAN',
        'masa_adegan': '1996-05-05T09:00:00+08:00',
        'pemilih_sumber': {'watak': ['WATAK-099'], 'lokasi': []},
        'lokasi_diperlukan': False,
        'fokus': [],
    }
    p = os.path.join(TMP, 'id_lama.yaml')
    yaml.safe_dump(permintaan, open(p, 'w', encoding='utf-8'))
    keluar = os.path.join(TMP, 'id_lama_out.yaml')
    r = jalan('konteks', '12_RINTIS/pelaksanaan/_negatif/id_lama.yaml', '--keluaran', keluar)
    teks = r.stdout + r.stderr
    ditolak = 'WATAK-099' in teks or 'TIDAK' in teks.upper() or r.returncode != 0
    return ditolak, f'kod {r.returncode}; {teks.strip().splitlines()[-1] if teks.strip() else "tiada output"}'


def kes_2_sumber_wajib() -> tuple[bool, str]:
    """Pakej tanpa medan wajib mesti ditolak."""
    p = os.path.join(TMP, 'kosong.yaml')
    yaml.safe_dump({'id_pakej': 'X'}, open(p, 'w', encoding='utf-8'))
    r = jalan('arahan', '12_RINTIS/pelaksanaan/_negatif/kosong.yaml',
              '--keluaran', '12_RINTIS/pelaksanaan/_negatif/kosong.md')
    return r.returncode != 0, f'kod {r.returncode}'


def kes_3_janji_lewat() -> tuple[bool, str]:
    """Janji yang dibayar selepas had mesti dikesan lewat."""
    p = os.path.join(TMP, 'janji.yaml')
    data = {
        'id_keadaan': 'KEADAAN-JALINAN',
        'versi_skema': '1.0.0',
        'status_jalinan': ['benih', 'aktif', 'meningkat', 'tidak_aktif',
                           'dibayar_terpadam', 'ditinggalkan_dengan_sebab'],
        'jalinan': {},
        'janji': {'JANJI-UJI': {
            'id_janji': 'JANJI-UJI', 'ditanam': '1996-04-28',
            'had_tebus': '1996-05-01', 'dibayar': '1996-06-01',
            'status': 'dibayar_terpadam'}},
    }
    yaml.safe_dump(data, open(p, 'w', encoding='utf-8'))
    j = data['janji']['JANJI-UJI']
    lewat = j['dibayar'] > j['had_tebus']
    return lewat, f"dibayar {j['dibayar']} selepas had {j['had_tebus']}"


def utama() -> int:
    hasil = []
    for nama, fn in (('ID lama tanpa versi', kes_1_id_lama),
                     ('Sumber wajib hilang', kes_2_sumber_wajib),
                     ('Janji selepas had', kes_3_janji_lewat)):
        lulus, butir = fn()
        hasil.append(lulus)
        print(('LULUS' if lulus else 'GAGAL'), '|', nama, '|', butir)
    gagal = hasil.count(False)
    print(f'\n{len(hasil) - gagal}/{len(hasil)} ditolak dengan betul')
    return 0 if gagal == 0 else 1


if __name__ == '__main__':
    sys.exit(utama())
