#!/usr/bin/env python3
from __future__ import annotations

from asas_pelaksanaan import PenghuraiArahan
from pathlib import Path
from typing import Any

from pencari_artifak import azam_rujukan
from asas_pelaksanaan import KegagalanPelaksanaan, tulis_yaml_secara_atom, baca_medan_bersarang, cincangan_json, baca_yaml, relatif, cincangan_sha256_fail, waktu_utc_semasa


def bandingkan(sebenar: Any, operator: str, dijangka: Any) -> bool:
    if operator == "EQ": return type(sebenar) is type(dijangka) and sebenar == dijangka
    if operator == "NE": return sebenar != dijangka
    if operator == "GTE": return sebenar is not None and sebenar >= dijangka
    if operator == "GT": return sebenar is not None and sebenar > dijangka
    if operator == "LTE": return sebenar is not None and sebenar <= dijangka
    if operator == "LT": return sebenar is not None and sebenar < dijangka
    if operator == 'DALAM': return sebenar in dijangka
    if operator == "TRUTHY": return bool(sebenar)
    if operator == 'WUJUD': return sebenar is not None
    raise KegagalanPelaksanaan('TIDAK_DIKETAHUI_SYARAT_OPERATOR', operator)


def sahkan_syarat(id_laluan: str, permintaan_laluan_fail: str | None = None) -> dict[str, Any]:
    daftar = baca_yaml('00_KAWALAN/PADANAN_SYARAT_PELAKSANAAN.yaml')
    syarat_2 = daftar.get('padanan', {}).get(id_laluan, [])
    permintaan = baca_yaml(permintaan_laluan_fail) if permintaan_laluan_fail else {}
    artifak_rujukan = permintaan.get('artifak_rujukan', []) if isinstance(permintaan, dict) else []
    if permintaan.get('pengaktifan_bendera',{}).get('adegan_ialah_intim') and id_laluan!='LALUAN-KEINTIMAN-ADEGAN':
        syarat_2=list(syarat_2)+daftar['padanan']['LALUAN-KEINTIMAN-ADEGAN']
    classes = baca_yaml('00_KAWALAN/KELAS_LALUAN_V16.yaml')['laluan']
    routes = baca_yaml('00_KAWALAN/DAFTAR_LALUAN.yaml')['laluan']
    registered = id_laluan in routes and id_laluan in classes
    senarai_hasil = [{'id_syarat':'LALUAN_BERDAFTAR', 'status':'LULUS' if registered else 'GAGAL', 'butiran':classes.get(id_laluan)}]
    if permintaan_laluan_fail:
        valid = isinstance(permintaan, dict) and permintaan.get('id_laluan', id_laluan)==id_laluan
        trigger = permintaan.get('pencetus') if isinstance(permintaan, dict) else None
        if trigger:
            mapping = baca_yaml('00_KAWALAN/INDEKS_PENCETUS.yaml')['pencetus']
            valid = valid and mapping.get(trigger, {}).get('id_laluan')==id_laluan
        senarai_hasil.append({'id_syarat':'IDENTITI_PERMINTAAN_SEPADAN','status':'LULUS' if valid else 'GAGAL'})
    if registered and classes[id_laluan]=='PENJANAAN_DRAF':
        provider = permintaan.get('dasar_penyedia', {})
        valid = provider.get('tugas_dibenarkan') is True and provider.get('pintasan_diminta') is not True and bool(provider.get('penyedia')) and bool(provider.get('disemak_oleh'))
        senarai_hasil.append({'id_syarat':'DASAR_PENYEDIA_DISAHKAN','status':'LULUS' if valid else 'GAGAL'})
    if id_laluan=='LALUAN-ADEGAN-PROSA':
        from memori_naratif import kesediaan
        ready=kesediaan()
        senarai_hasil.append({'id_syarat':'KEADAAN_NARATIF_SEDIA','status':'LULUS' if ready['sedia_kanun'] else 'GAGAL','butiran':ready['kekurangan']})
    sumber_rujukan_senarai_nilai_cincangan = {}
    for syarat in syarat_2:
        operator = syarat["operator"]
        sebenar = None
        butiran = None
        try:
            if operator == 'ARTIFAK_RUJ_DIKUNCI':
                peranan = syarat['artifak_peranan']
                padanan_5 = [butiran_2 for butiran_2 in artifak_rujukan if butiran_2.get('peranan') == peranan]
                if len(padanan_5) != 1:
                    raise KegagalanPelaksanaan('WAJIB_ARTIFAK_PERANAN', peranan)
                diselesaikan = azam_rujukan(padanan_5)[0]
                expected={'sumber_rujukan_adegan_kontrak':'KONTRAK_ADEGAN','sumber_rujukan_plot_ringkas':'PLOT_RINGKAS','sumber_rujukan_plot_terperinci':'PLOT_TERPERINCI'}.get(peranan)
                if expected and diselesaikan['jenis_artifak']!=expected:
                    raise KegagalanPelaksanaan('JENIS_ARTIFAK_PERANAN_TIDAK_SEPADAN',peranan)
                sebenar = diselesaikan["status"]
                lulus = sebenar == 'DILULUSKAN_DAN_DIKUNCI'
                butiran = diselesaikan['laluan_fail']
                sumber_rujukan_senarai_nilai_cincangan[diselesaikan['laluan_fail']] = diselesaikan["sha256"]
            else:
                if syarat.get('sumber_rujukan'):
                    sumber_rujukan = syarat['sumber_rujukan']
                    data = baca_yaml(sumber_rujukan)
                    sumber_rujukan_senarai_nilai_cincangan[sumber_rujukan] = cincangan_sha256_fail(sumber_rujukan)
                    sebenar = baca_medan_bersarang(data, syarat['laluan_fail'])
                else:
                    sebenar = baca_medan_bersarang(permintaan, syarat.get('permintaan_laluan_fail', ""))
                lulus = bandingkan(sebenar, operator, syarat.get('dijangka'))
        except (KegagalanPelaksanaan, TypeError, ValueError, KeyError) as exc:
            lulus = False
            butiran = str(exc)
        senarai_hasil.append({
            'id_syarat': syarat['id_syarat'],
            "status": 'LULUS' if lulus else 'GAGAL',
            'sebenar': sebenar,
            'dijangka': syarat.get('dijangka'),
            'butiran': butiran,
        })
    laporan = {
        'id_laporan': f"SYARAT-{id_laluan}-{waktu_utc_semasa()}",
        'versi_skema': '1.5.0',
        'id_laluan': id_laluan,
        'masa_dicipta': waktu_utc_semasa(),
        'permintaan_laluan_fail': relatif(permintaan_laluan_fail) if permintaan_laluan_fail else None,
        'permintaan_sha256': cincangan_sha256_fail(permintaan_laluan_fail) if permintaan_laluan_fail else None,
        'sumber_rujukan_senarai_nilai_cincangan': sumber_rujukan_senarai_nilai_cincangan,
        "status": 'LULUS' if all(butiran_2["status"] == 'LULUS' for butiran_2 in senarai_hasil) else 'GAGAL',
        'hasil': senarai_hasil,
    }
    laporan['laporan_sha256'] = cincangan_json(laporan)
    return laporan


def utama() -> int:
    penghurai = PenghuraiArahan(description='Semak syarat wajib sebelum menjalankan sesuatu laluan.')
    penghurai.add_argument('id_laluan')
    penghurai.add_argument('--permintaan')
    penghurai.add_argument('--keluaran', required=True)
    args = penghurai.parse_args()
    try:
        laporan = sahkan_syarat(args.id_laluan, args.permintaan)
        tulis_yaml_secara_atom(args.keluaran, laporan, refuse_overwrite=True)
    except KegagalanPelaksanaan as exc:
        print(str(exc))
        return 2
    print(relatif(args.keluaran))
    print(laporan["status"])
    return 0 if laporan["status"] == 'LULUS' else 3


if __name__ == "__main__":
    raise SystemExit(utama())

