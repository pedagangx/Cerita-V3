#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from asas_pelaksanaan import AKAR, baca_yaml


WAJIB = [
    '00_KAWALAN/DASAR_KONTEKS.yaml',
    '00_KAWALAN/SKEMA_PAKEJ_KONTEKS.yaml',
    '00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml',
    '00_KAWALAN/ANTARA_MUKA_PENYESUAI_PENYEDIA.yaml',
    '00_KAWALAN/MATRIKS_SYARAT_MUTU.yaml',
    '01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml',
    '11_ALAT/pembina_pakej_konteks.py',
    '11_ALAT/penyusun_arahan.py',
    '11_ALAT/penghurai_dan_pembaik_respons.py',
    '11_ALAT/penyusun_segmen.py',
    '11_ALAT/penyesuai_luaran_manual.py',
    '11_ALAT/penyemak_syarat_pelaksanaan.py',
    '11_ALAT/penyemak_bahasa_melayu.py',
    '11_ALAT/pelaksana_audit_mutu.py',
    '11_ALAT/pengurus_urus_niaga_perubahan.py',
    '11_ALAT/kitar_hayat_artifak.py',
]


def utama() -> int:
    kegagalan_2 = []
    for butiran_2 in WAJIB:
        if not (AKAR / butiran_2).exists():
            kegagalan_2.append(f"tiada {butiran_2}")
    projek = baca_yaml('01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml')
    profil_2 = baca_yaml('00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml').get('profil', {})
    aktif = projek.get('profil_aktif')
    profil = profil_2.get(aktif)
    if not profil:
        kegagalan_2.append(f"profil aktif tidak ditemui: {aktif}")
    else:
        peruntukan = profil.get('peruntukan_keluaran', {})
        if peruntukan.get('nilai_had_mutlak') != 800 or peruntukan.get("unit") != 'PERKATAAN':
            kegagalan_2.append(f"Had pengeluaran aktif mestilah 800 PERKATAAN; dapat {peruntukan}")
        if peruntukan.get('melebihi_had_tindakan') != 'TOLAK_DAN_CUBA_SEMULA':
            kegagalan_2.append('Permintaan berlebihan perlu ditolak dan dicuba semula.')
    if projek.get('profil_sandaran') is not None:
        kegagalan_2.append('Peralihan automatik kepada profil sandaran mesti dinyahaktifkan')
    rintis_permintaan = baca_yaml('12_RINTIS/PROJEK_RINTIS_MINIMUM/permintaan_konteks.yaml')
    if rintis_permintaan.get('dasar_penyedia', {}).get('tugas_dibenarkan') is not True:
        kegagalan_2.append('Perakuan bahawa dasar penyedia membenarkan tugas rintis belum diberikan.')
    print(f"Kesediaan rintis: {'GAGAL' if kegagalan_2 else 'LULUS'}")
    print(f"Profil aktif: {aktif}")
    if profil:
        print(f"Had keluaran: {profil['peruntukan_keluaran']['nilai_had_mutlak']} {profil['peruntukan_keluaran']['unit']}")
    for kegagalan in kegagalan_2:
        print(f"- {kegagalan}")
    return 1 if kegagalan_2 else 0


if __name__ == "__main__":
    raise SystemExit(utama())
