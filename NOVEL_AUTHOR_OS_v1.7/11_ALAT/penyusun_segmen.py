#!/usr/bin/env python3
from __future__ import annotations

from asas_pelaksanaan import PenghuraiArahan
from pathlib import Path

from asas_pelaksanaan import KegagalanPelaksanaan, tulis_yaml_secara_atom, baca_yaml, relatif, cincangan_sha256_fail, pengenal_ringkas, waktu_utc_semasa
from asas_pelaksanaan import cincangan_json
from kontrak_v16 import wajib,destinasi_draf
from storan_berjurnal import kunci_projek


def cantum_segmen(laluan: list[str], keluaran: str, id_dokumen: str, tajuk_2: str) -> Path:
    with kunci_projek():return _cantum(laluan,keluaran,id_dokumen,tajuk_2)

def _cantum(laluan,keluaran,id_dokumen,tajuk_2):
    wajib(bool(laluan),'SEGMEN_KOSONG','')
    destinasi_draf(keluaran)
    rekod_3 = []
    for asal_laluan_fail in laluan:
        data = baca_yaml(asal_laluan_fail)
        if data.get('jenis_artifak') != 'SEGMEN_PROSA' or data.get("status") != 'DRAF':
            raise KegagalanPelaksanaan('SEGMEN_ARTIFAK_TIDAK_SAH', asal_laluan_fail)
        rekod_3.append((Path(asal_laluan_fail), data))
    first=rekod_3[0][1]
    seen_beats=[];source_versions={}
    for _,data in rekod_3:
        c=data['kandungan'];g=data.get('gambaran_masukan',{})
        wajib(type(c.get('indeks_segmen')) is int and c['indeks_segmen']>0,'SEGMEN_INDEKS_TIDAK_SAH','')
        for key in ('id_bab','id_adegan','urutan_bab','urutan_adegan','id_kontrak_adegan_sumber'):
            wajib(c.get(key) and c[key]==first['kandungan'].get(key),'SEGMEN_ASAL_USUL_TIDAK_SEPADAN',key)
        for key in ('id_projek','id_cabang','id_snapshot'):
            wajib(g.get(key) and g[key]==first.get('gambaran_masukan',{}).get(key),'SEGMEN_SNAPSHOT_TIDAK_SEPADAN',key)
        for beat in c['senarai_id_detik']:
            wajib(beat not in seen_beats,'SEGMEN_DETIK_BERTINDIH',beat);seen_beats.append(beat)
        for source in g.get('versi_sumber',[]):
            p=source['laluan_fail'];digest=source['sha256']
            wajib(source_versions.get(p,digest)==digest and cincangan_sha256_fail(p)==digest,'SEGMEN_SUMBER_LAPUK',p)
            source_versions[p]=digest
    rekod_3.sort(key=lambda butiran_2: int(butiran_2[1]['kandungan']['indeks_segmen']))
    indeks_2 = [int(butiran_2[1]['kandungan']['indeks_segmen']) for butiran_2 in rekod_3]
    full_beats=first['gambaran_masukan'].get('urutan_detik_kontrak')
    if full_beats:
        actual=[beat for _,data in rekod_3 for beat in data['kandungan']['senarai_id_detik']]
        wajib(actual==full_beats,'SEGMEN_LIPUTAN_DETIK_TIDAK_LENGKAP',actual)
    if indeks_2 != list(range(1, len(indeks_2) + 1)):
        raise KegagalanPelaksanaan('SEGMEN_KEKURANGAN_ATAU_PENDUA', str(indeks_2))
    senarai_id_adegan = {butiran_2[1]['kandungan']['id_adegan'] for butiran_2 in rekod_3}
    if len(senarai_id_adegan) != 1:
        raise KegagalanPelaksanaan('SEGMEN_ADEGAN_TIDAK_SEPADAN', str(sorted(senarai_id_adegan)))
    if not rekod_3[-1][1]['kandungan'].get('segmen_terakhir'):
        raise KegagalanPelaksanaan('AKHIR_SEGMEN_TIDAK_DITANDAKAN', str(indeks_2[-1]))
    for _laluan_fail, data in rekod_3[:-1]:
        wajib(data['kandungan'].get('segmen_terakhir') is False,'SEGMEN_PENAMAT_AWAL',data['id_dokumen'])
        kapsul = data['kandungan'].get('kapsul_sambungan') or {}
        if not kapsul:
            raise KegagalanPelaksanaan('SAMBUNGAN_KAPSUL_TIADA', data['id_dokumen'])
    for (_,previous),(_,following) in zip(rekod_3,rekod_3[1:]):
        wajib(following['gambaran_masukan'].get('kapsul_sebelum_sha256')==cincangan_json(previous['kandungan']['kapsul_sambungan']),'KAPSUL_RANTAI_TIDAK_SEPADAN',following['id_dokumen'])
    pertama = rekod_3[0][1]['kandungan']
    prosa = "\n\n".join(butiran_2[1]['kandungan']['segmen_prosa'].strip() for butiran_2 in rekod_3).strip()
    artifak = {
        'id_dokumen': pengenal_ringkas(id_dokumen),
        'tajuk': tajuk_2,
        'jenis_artifak': 'DRAF_PROSA',
        'versi_skema': '1.6.0',
        'versi': 1,
        "status": 'DRAF',
        'kuasa_rujukan': 'DICADANGKAN',
        'masa_dicipta': waktu_utc_semasa(),
        'dicipta_oleh': 'PENYUSUN_SEGMEN',
        'gambaran_masukan': {
            'id_projek':first['gambaran_masukan']['id_projek'],
            'id_cabang':first['gambaran_masukan']['id_cabang'],
            'id_snapshot':first['gambaran_masukan']['id_snapshot'],
            'id_laluan': 'LALUAN-CANTUM-SEGMEN',
            'jam_induk': None,
            'versi_sumber': [{'laluan_fail':p,'sha256':h} for p,h in source_versions.items()]+[
                {'laluan_fail': relatif(laluan_fail), 'id_dokumen': data['id_dokumen'], "sha256": cincangan_sha256_fail(laluan_fail)}
                for laluan_fail, data in rekod_3
            ],
        },
        'asal_usul': [{'sumber_rujukan_segmen': data['id_dokumen']} for _laluan_fail, data in rekod_3],
        'kandungan': {
            'id_bab': pertama.get('id_bab'),
            'urutan_bab': pertama.get('urutan_bab'),
            'id_adegan': pertama.get('id_adegan'),
            'urutan_adegan': pertama.get('urutan_adegan'),
            'id_kontrak_adegan_sumber': pertama.get('id_kontrak_adegan_sumber'),
            'prosa': prosa,
            'laporan_olah': {
                'bilangan_segmen': len(rekod_3),
                'senarai_id_segmen': [data['id_dokumen'] for _laluan_fail, data in rekod_3],
                'wajib_peralihan_semakan': True,
                'wajib_melayu_jaminan_mutu': True,
            },
        },
        'ketidakpastian': [x for _,d in rekod_3 for x in d.get('ketidakpastian',[])],
        'belum_diputuskan_keputusan': ['PERALIHAN_KESEPADUAN_SEMAKAN', 'MELAYU_JAMINAN_MUTU_TIDAK_JALANKAN']+[x for _,d in rekod_3 for x in d.get('belum_diputuskan_keputusan',[])],
        'cadangan_perubahan': [perubahan_keadaan for _laluan_fail, data in rekod_3 for perubahan_keadaan in data.get('cadangan_perubahan', [])],
        'laporan_pengesah': {
            "status": 'TIDAK_JALANKAN',
            'laporan_laluan_fail': None,
            'laporan_sha256': None,
            'id_proses': None,
            'subjek_sha256': None,
        },
    }
    return tulis_yaml_secara_atom(keluaran, artifak, refuse_overwrite=True)


def utama() -> int:
    penghurai = PenghuraiArahan(description='Cantumkan segmen prosa mengikut urutan menjadi satu draf.')
    penghurai.add_argument('segmen', nargs="+")
    penghurai.add_argument('--keluaran', required=True)
    penghurai.add_argument('--id-dokumen', required=True)
    penghurai.add_argument('--tajuk', required=True)
    args = penghurai.parse_args()
    try:
        laluan_fail = cantum_segmen(args.segmen, args.keluaran, args.id_dokumen, args.tajuk)
    except KegagalanPelaksanaan as exc:
        print(str(exc))
        return 2
    print(relatif(laluan_fail))
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
