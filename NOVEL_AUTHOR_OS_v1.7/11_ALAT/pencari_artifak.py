#!/usr/bin/env python3
from __future__ import annotations

from asas_pelaksanaan import PenghuraiArahan
import hashlib
from pathlib import Path
from typing import Any

import yaml

from asas_pelaksanaan import AKAR, KegagalanPelaksanaan, baca_yaml, relatif, cincangan_sha256_fail, laluan_selamat


def sahkan_kunci_integriti(laluan_fail: Path, data: dict[str, Any]) -> None:
    kunci_ruj = data.get('rekod_penguncian')
    disimpan_nilai_cincangan = data.get("sha256")
    if not kunci_ruj or not disimpan_nilai_cincangan:
        raise KegagalanPelaksanaan('KUNCI_INTEGRITI_METADATA_TIADA', relatif(laluan_fail))
    kunci_laluan_fail = laluan_selamat(kunci_ruj)
    if kunci_laluan_fail.parent != laluan_fail.parent:
        raise KegagalanPelaksanaan('KUNCI_REKOD_ZON_TIDAK_SAH', str(kunci_ruj))
    if not kunci_laluan_fail.exists():
        raise KegagalanPelaksanaan('KUNCI_REKOD_TIDAK_DITEMUI', str(kunci_ruj))
    kunci = baca_yaml(kunci_laluan_fail) or {}
    if kunci.get('dikunci_laluan_fail') != relatif(laluan_fail):
        raise KegagalanPelaksanaan('KUNCI_REKOD_SASARAN_TIDAK_SEPADAN', relatif(laluan_fail))
    sebelum_penguncian = dict(data)
    sebelum_penguncian.pop("sha256", None)
    sebenar = hashlib.sha256(
        yaml.safe_dump(sebelum_penguncian, sort_keys=False, allow_unicode=True).encode("utf-8")
    ).hexdigest()
    if sebenar != disimpan_nilai_cincangan or kunci.get('sha256_bagi_sebelum_penguncian_muatan') != disimpan_nilai_cincangan:
        raise KegagalanPelaksanaan('KUNCI_NILAI_CINCANGAN_TIDAK_SEPADAN', relatif(laluan_fail))
    from autoriti_kelulusan import LEJAR
    receipt = kunci.get('rekod_kelulusan', {})
    used = baca_yaml(LEJAR)['digunakan'].get(receipt.get('id_kelulusan'))
    if not used or used.get('artifak_sha256') != disimpan_nilai_cincangan or used.get('sasaran') != relatif(laluan_fail):
        raise KegagalanPelaksanaan('KUNCI_KELULUSAN_TIDAK_DISAHKAN', relatif(laluan_fail))
    from autoriti_kelulusan import sahkan_kelulusan
    from asas_pelaksanaan import hurai_yaml_ketat,cincangan_sha256_teks,cincangan_json
    proof=kunci.get('kelulusan_bertandatangan');scope=kunci.get('skop',{})
    if not isinstance(proof,dict) or cincangan_sha256_teks(kunci.get('sumber_asal_teks',''))!=scope.get('sumber_sha256'):
        raise KegagalanPelaksanaan('KUNCI_BUKTI_ASAL_TIDAK_SAH',relatif(laluan_fail))
    sahkan_kelulusan(proof,'KUNCI_ARTIFAK',scope,semak_guna=False,sah_pada=kunci.get('diluluskan_pada'))
    metadata=kunci.get('metadata_penguncian',{})
    fields={'status','kuasa_rujukan','diluluskan_oleh','tarikh_kelulusan','laporan_pengesah','rekod_kelulusan','rekod_penguncian'}
    if set(metadata)!=fields or metadata['status']!='DILULUSKAN_DAN_DIKUNCI' or metadata['kuasa_rujukan']!='KANON' or metadata['diluluskan_oleh']!=proof['muatan']['penyemak'] or proof['muatan']['id_kelulusan']!=receipt.get('id_kelulusan'):
        raise KegagalanPelaksanaan('KUNCI_METADATA_TIDAK_SAH',relatif(laluan_fail))
    expected=hurai_yaml_ketat(kunci['sumber_asal_teks']);expected.update(metadata);expected.pop('sha256',None)
    actual=dict(data);actual.pop('sha256',None)
    if cincangan_json(expected)!=cincangan_json(actual) or scope.get('sasaran')!=relatif(laluan_fail):
        raise KegagalanPelaksanaan('KUNCI_KANDUNGAN_BERUBAH',relatif(laluan_fail))


def kitar_hayat_zon() -> dict[str, Path]:
    dasar = baca_yaml('00_KAWALAN/DASAR_KITAR_HAYAT.yaml')
    return {nama: AKAR / rekod['laluan_fail'] for nama, rekod in dasar.get('zon', {}).items()}


def azam_artifak(
    id_dokumen: str,
    versi: int | None = None,
    *,
    allowed_zones: tuple[str, ...] = ('DILULUSKAN_DAN_DIKUNCI',),
) -> dict[str, Any]:
    zon_2 = kitar_hayat_zon()
    calon_2: list[tuple[Path, dict[str, Any], str]] = []
    for nama_zon in allowed_zones:
        zon = zon_2.get(nama_zon)
        if zon is None:
            raise KegagalanPelaksanaan('TIDAK_DIKETAHUI_KITAR_HAYAT_ZON', nama_zon)
        for laluan_fail in zon.rglob("*.yaml"):
            if laluan_fail.name.endswith(".lock.yaml"):
                continue
            try:
                data = baca_yaml(laluan_fail) or {}
            except Exception:
                continue
            if data.get('id_dokumen') != id_dokumen:
                continue
            if versi is not None and data.get('versi') != versi:
                continue
            calon_2.append((laluan_fail, data, nama_zon))
    if not calon_2:
        suffix = f" versi {versi}" if versi is not None else ""
        raise KegagalanPelaksanaan('ARTIFAK_TIDAK_DITEMUI', f"{id_dokumen}{suffix}")
    if versi is None:
        tertinggi = max(int(butiran_2[1].get('versi', 0)) for butiran_2 in calon_2)
        calon_2 = [butiran_2 for butiran_2 in calon_2 if int(butiran_2[1].get('versi', 0)) == tertinggi]
    if len(calon_2) != 1:
        raise KegagalanPelaksanaan(
            'ARTIFAK_TIDAK_JELAS',
            f"{id_dokumen}: {[relatif(butiran_2[0]) for butiran_2 in calon_2]}",
        )
    laluan_fail, data, nama_zon = calon_2[0]
    if nama_zon == 'DILULUSKAN_DAN_DIKUNCI' and data.get("status") != 'DILULUSKAN_DAN_DIKUNCI':
        raise KegagalanPelaksanaan('DIKUNCI_ZON_STATUS_TIDAK_SEPADAN', relatif(laluan_fail))
    if nama_zon == 'DILULUSKAN_DAN_DIKUNCI':
        sahkan_kunci_integriti(laluan_fail, data)
    return {
        'id_dokumen': id_dokumen,
        'versi': data.get('versi'),
        'jenis_artifak': data.get('jenis_artifak'),
        "status": data.get("status"),
        'zon': nama_zon,
        'laluan_fail': relatif(laluan_fail),
        "sha256": cincangan_sha256_fail(laluan_fail),
        "data": data,
    }


def azam_rujukan(rujukan: list[dict[str, Any]], *, allowed_zones=('DILULUSKAN_DAN_DIKUNCI',)) -> list[dict[str, Any]]:
    senarai_hasil = []
    for ruj in rujukan:
        if not isinstance(ruj, dict) or not ruj.get('id_dokumen'):
            raise KegagalanPelaksanaan('ARTIFAK_RUJ_TIDAK_SAH', str(ruj))
        if ruj.get('versi') is not None and (type(ruj.get('versi')) is not int or ruj['versi']<1):
            raise KegagalanPelaksanaan('ARTIFAK_VERSI_TIDAK_SAH', str(ruj.get('versi')))
        zon_2 = tuple(ruj.get('dibenarkan_zon', allowed_zones))
        if not zon_2 or not set(zon_2) <= set(allowed_zones):
            raise KegagalanPelaksanaan('ZON_RUJUKAN_TIDAK_DIBENARKAN', str(zon_2))
        diselesaikan = azam_artifak(ruj['id_dokumen'], ruj.get('versi'), allowed_zones=zon_2)
        diselesaikan['peranan'] = ruj.get('peranan', 'kebergantungan')
        senarai_hasil.append(diselesaikan)
    return senarai_hasil


def utama() -> int:
    penghurai = PenghuraiArahan(description='Selesaikan artifak SISTEM Pengarang yang tepat tanpa memuatkan direktori')
    penghurai.add_argument('id_dokumen')
    penghurai.add_argument('--versi', type=int)
    penghurai.add_argument('--zon', action="append", default=[])
    args = penghurai.parse_args()
    try:
        hasil = azam_artifak(
            args.id_dokumen,
            args.versi,
            allowed_zones=tuple(args.zon or ['DILULUSKAN_DAN_DIKUNCI']),
        )
    except KegagalanPelaksanaan as exc:
        print(str(exc))
        return 2
    boleh_dicetak = {key: nilai_2 for key, nilai_2 in hasil.items() if key != "data"}
    print(yaml.safe_dump(boleh_dicetak, sort_keys=False, allow_unicode=True).rstrip())
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
