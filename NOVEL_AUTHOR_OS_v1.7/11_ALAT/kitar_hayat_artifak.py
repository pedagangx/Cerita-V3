#!/usr/bin/env python3
from __future__ import annotations

from asas_pelaksanaan import PenghuraiArahan
from copy import deepcopy
from pathlib import Path
from typing import Any

from asas_pelaksanaan import KegagalanPelaksanaan, tulis_yaml_secara_atom, tulis_teks_secara_atom, cincangan_json, baca_yaml, relatif, laluan_selamat, cincangan_sha256_fail, waktu_utc_semasa


from storan_berjurnal import kunci_projek,urus_fail
from asas_pelaksanaan import yaml_tekal,cincangan_sha256_teks

ZON = {
    'DRAF': '07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN',
    'DALAM_SEMAKAN': '07_ARTIFAK/10_DALAM_SEMAKAN',
}

PERATURAN_TINDAKAN = {
    'serahkan': {'dari_zon': 'DRAF', 'status_dari': 'DRAF', 'ke_zon': 'DALAM_SEMAKAN', 'status_ke': 'DALAM_SEMAKAN'},
    'pulangkan': {'dari_zon': 'DALAM_SEMAKAN', 'status_dari': 'DALAM_SEMAKAN', 'ke_zon': 'DRAF', 'status_ke': 'DRAF'},
    'tolak': {'dari_zon': 'DALAM_SEMAKAN', 'status_dari': 'DALAM_SEMAKAN', 'ke_zon': 'DRAF', 'status_ke': 'DITOLAK'},
    'buka_semula': {'dari_zon': 'DRAF', 'status_dari': 'DITOLAK', 'ke_zon': 'DRAF', 'status_ke': 'DRAF'},
}


def peralihan_peraturan(status: str, action: str) -> dict[str, str]:
    peraturan = PERATURAN_TINDAKAN.get(action)
    if not peraturan:
        raise KegagalanPelaksanaan('KITAR_HAYAT_TINDAKAN_TIDAK_DIKETAHUI', action)
    if status != peraturan['status_dari']:
        raise KegagalanPelaksanaan('KITAR_HAYAT_STATUS_TIDAK_SEPADAN', f"{status} tidak boleh {action}")
    return peraturan


def _peralihan(sumber_rujukan_hujah: str, action: str, pelaku: str, sebab: str, resit_hujah: str) -> tuple[Path, Path]:
    sumber_rujukan = laluan_selamat(sumber_rujukan_hujah, must_exist=True)
    resit_sasaran = laluan_selamat(resit_hujah)
    from kontrak_v16 import wajib
    receipt_root=laluan_selamat('09_REKOD/LAPORAN_PELAKSANAAN')
    wajib(resit_sasaran.parent==receipt_root and resit_sasaran.suffix=='.yaml','DESTINASI_RESIT_TIDAK_SAH',resit_hujah)
    if resit_sasaran.exists():
        raise KegagalanPelaksanaan('TOLAK_TULIS_GANTI', relatif(resit_sasaran))
    if sumber_rujukan.suffix.lower() not in {".yaml", ".yml"}:
        raise KegagalanPelaksanaan('WAJIB_ARTIFAK_YAML', relatif(sumber_rujukan))
    data = baca_yaml(sumber_rujukan)
    if not isinstance(data, dict) or not data.get('id_dokumen') or not data.get('jenis_artifak'):
        raise KegagalanPelaksanaan('WAJIB_ARTIFAK_METADATA', relatif(sumber_rujukan))
    peraturan = peralihan_peraturan(str(data.get("status")), action)
    dijangka_ibu_bapa = laluan_selamat(ZON[peraturan['dari_zon']])
    if sumber_rujukan.parent != dijangka_ibu_bapa:
        raise KegagalanPelaksanaan('KITAR_HAYAT_SUMBER_RUJUKAN_ZON_TIDAK_SEPADAN', f"dijangka {relatif(dijangka_ibu_bapa)}")
    if action in {'pulangkan', 'tolak', 'buka_semula'} and not sebab.strip():
        raise KegagalanPelaksanaan('WAJIB_KITAR_HAYAT_SEBAB', action)
    if not pelaku.strip():
        raise KegagalanPelaksanaan('WAJIB_KITAR_HAYAT_PELAKU', action)

    sebelum_cincangan = cincangan_sha256_fail(sumber_rujukan)
    dikemaskini = deepcopy(data)
    dikemaskini["status"] = peraturan['status_ke']
    dikemaskini.setdefault('kitar_hayat_sejarah', []).append({
        'tindakan': action.upper(),
        'status_dari': peraturan['status_dari'],
        'status_ke': peraturan['status_ke'],
        'pelaku': pelaku,
        'sebab': sebab,
        'pada': waktu_utc_semasa(),
        'sumber_rujukan_sha256': sebelum_cincangan,
    })
    sasaran = laluan_selamat(ZON[peraturan['ke_zon']]) / sumber_rujukan.name
    sama_laluan_fail = sasaran == sumber_rujukan
    if not sama_laluan_fail and sasaran.exists():
        raise KegagalanPelaksanaan('TOLAK_TULIS_GANTI', relatif(sasaran))
    resit = {
        'id_laporan': f"KITAR_HAYAT-{data['id_dokumen']}-V{data.get('versi')}-{action.upper()}",
        'versi_skema': '1.5.0',
        'masa_dicipta': waktu_utc_semasa(),
        "status": 'LULUS',
        'tindakan': action.upper(),
        'pelaku': pelaku,
        'sebab': sebab,
        'laluan_sumber': relatif(sumber_rujukan),
        'sumber_rujukan_sha256': sebelum_cincangan,
        'laluan_sasaran': relatif(sasaran),
        'sasaran_sha256': cincangan_sha256_teks(yaml_tekal(dikemaskini)),
    }
    resit['laporan_sha256'] = cincangan_json(resit)
    changes={relatif(sasaran):yaml_tekal(dikemaskini),relatif(resit_sasaran):yaml_tekal(resit)}
    if not sama_laluan_fail:changes[relatif(sumber_rujukan)]=None
    urus_fail(changes,baharu=([relatif(sasaran)] if not sama_laluan_fail else [])+[relatif(resit_sasaran)])
    return sasaran,resit_sasaran


def peralihan(*args,**kwargs):
    with kunci_projek():return _peralihan(*args,**kwargs)


def utama() -> int:
    penghurai = PenghuraiArahan(description='Ubah status artifak dan rekodkan peralihan sebelum kelulusan.')
    penghurai.add_argument('tindakan', choices=sorted(PERATURAN_TINDAKAN))
    penghurai.add_argument('sumber_rujukan')
    penghurai.add_argument('--pelaku', required=True)
    penghurai.add_argument('--sebab', default="")
    penghurai.add_argument('--resit', required=True)
    args = penghurai.parse_args()
    try:
        sasaran, resit = peralihan(args.sumber_rujukan, args.tindakan, args.pelaku, args.sebab, args.resit)
    except (KegagalanPelaksanaan, OSError) as exc:
        print(str(exc))
        return 2
    print(relatif(sasaran))
    print(relatif(resit))
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
