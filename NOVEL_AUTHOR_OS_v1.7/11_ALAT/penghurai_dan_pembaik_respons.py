#!/usr/bin/env python3
from __future__ import annotations

from asas_pelaksanaan import PenghuraiArahan
from pathlib import Path
import json
import re
from typing import Any

import yaml

from asas_pelaksanaan import (
    KegagalanPelaksanaan,
    tulis_yaml_secara_atom,
    kira_unit,
    baca_yaml,
    relatif,
    laluan_selamat,
    cincangan_sha256_fail,
    pengenal_ringkas,
    waktu_utc_semasa,
    hurai_yaml_ketat,
    cincangan_json,
)


from kontrak_v16 import wajib,objek,senarai,teks,medan_dikenali,sahkan_kandungan,sahkan_pakej,destinasi_draf

MULA = '---MULA_RESPONS_SISTEM_PENGARANG---'
TAMAT = '---TAMAT_RESPONS_SISTEM_PENGARANG---'


def jalur_pagar(text: str) -> str:
    dilucutkan = text.strip()
    if dilucutkan.startswith("```") and dilucutkan.endswith("```"):
        baris_2 = dilucutkan.splitlines()
        return "\n".join(baris_2[1:-1]).strip()
    return dilucutkan


def penguraian_perkataan_respons(asal_2: str) -> dict[str, Any]:
    if asal_2.count(MULA)!=1 or asal_2.count(TAMAT)!=1 or not asal_2.strip().startswith(MULA) or not asal_2.strip().endswith(TAMAT):
        raise KegagalanPelaksanaan('RESPONS_PENANDA_TIADA', 'SISTEM Pengarang Dijangka mula/tamat penanda')
    tubuh = asal_2.split(MULA, 1)[1].split(TAMAT, 1)[0]
    tubuh = jalur_pagar(tubuh)
    try:
        muatan = hurai_yaml_ketat(tubuh)
        objek(muatan, "respons")
    except Exception as exc:
        raise KegagalanPelaksanaan('RESPONS_YAML_TIDAK_SAH', str(exc)) from exc
    required = {'artifak', 'kapsul_sambungan', 'cadangan_perubahan', 'ketidakpastian', 'cadangan_penyuntingan'}
    tiada = sorted(required - set(muatan))
    if tiada:
        raise KegagalanPelaksanaan('RESPONS_SENARAI_MEDAN_TIADA', str(tiada))
    medan_dikenali(muatan, required | {'belum_diputuskan_keputusan'}, 'respons')
    for key in ('cadangan_perubahan','ketidakpastian','cadangan_penyuntingan','belum_diputuskan_keputusan'):
        senarai(muatan.get(key,[]),key)
    objek(muatan['kapsul_sambungan'],'kapsul_sambungan')
    return muatan


def penguraian_watak_respons(asal_2: str) -> dict[str, Any]:
    prosa_padanan = re.fullmatch(r"\s*<P>(.*?)</P><C>(.*?)</C>\s*", asal_2, flags=re.DOTALL)
    if not prosa_padanan:
        raise KegagalanPelaksanaan('PADAT_RESPONS_TIDAK_SAH', 'Dijangka <P>...</P><C>{...}</C>')
    prosa = prosa_padanan.group(1).strip()
    try:
        def unique(pairs):
            d={}
            for k,v in pairs:
                if k in d:raise ValueError("Kunci JSON pendua")
                d[k]=v
            return d
        kapsul = json.loads(prosa_padanan.group(2),object_pairs_hook=unique)
        objek(kapsul,"kapsul padat")
        medan_dikenali(kapsul,{"b","n","f"},"kapsul padat")
        wajib(type(kapsul.get("f")) is bool,"RESPONS_JENIS_TIDAK_SAH","f")
    except (json.JSONDecodeError, ValueError) as exc:
        raise KegagalanPelaksanaan('PADAT_KAPSUL_TIDAK_SAH', str(exc)) from exc
    return {
        'artifak': {'kandungan': {'segmen_prosa': prosa}},
        'kapsul_sambungan': {
            'id_detik_terakhir': kapsul.get("b"),
            'permulaan_segmen_seterusnya': kapsul.get("n"),
            'segmen_terakhir': kapsul["f"],
        },
        'cadangan_perubahan': [],
        'ketidakpastian': [],
        'cadangan_penyuntingan': [],
    }


def normalisasi_muatan(muatan, pakej, asal_laluan_fail):
    from copy import deepcopy
    supplied=objek(muatan.get('artifak'),'artifak')
    medan_dikenali(supplied,{'id_dokumen','tajuk','jenis_artifak','kandungan'},'artifak')
    content=deepcopy(objek(supplied.get('kandungan'),'artifak.kandungan'))
    kind=pakej['kontrak_keluaran']['jenis_artifak'];seg=pakej['kontrak_keluaran']['segmen'];task=pakej.get('tugas',{})
    wajib(supplied.get('jenis_artifak',kind)==kind,'RESPONS_JENIS_ARTIFAK_TIDAK_SEPADAN',kind)
    compact=pakej['kontrak_keluaran']['peruntukan']['unit']=='AKSARA'
    if compact:
        for k in ('id_bab','urutan_bab','id_adegan','urutan_adegan','id_kontrak_adegan_sumber'):content[k]=task.get(k)
        content.update(indeks_segmen=seg['indeks'],senarai_id_detik=seg['senarai_id_detik'],segmen_terakhir=muatan['kapsul_sambungan']['segmen_terakhir'])
    sahkan_kandungan(content,kind,task,seg)
    capsule=muatan['kapsul_sambungan']
    medan_dikenali(capsule,{'id_detik_terakhir','permulaan_segmen_seterusnya','kedudukan_dan_objek_aktif','kesan_emosi_yang_berlarutan','tindakan_belum_selesai','segmen_terakhir'},'kapsul')
    if kind=='SEGMEN_PROSA':
        if 'segmen_terakhir' in capsule:wajib(type(capsule['segmen_terakhir']) is bool and capsule['segmen_terakhir']==content['segmen_terakhir'],'KAPSUL_PENAMAT_TIDAK_SEPADAN','')
        if content['senarai_id_detik']:wajib(capsule.get('id_detik_terakhir')==content['senarai_id_detik'][-1],'KAPSUL_DETIK_TIDAK_SEPADAN','')
        if not content['segmen_terakhir']:teks(capsule.get('permulaan_segmen_seterusnya'),'permulaan_segmen_seterusnya')
        content['kapsul_sambungan']=deepcopy(capsule)
    docid=supplied.get('id_dokumen') or f"HASIL-{pakej['id_pakej']}-{seg.get('indeks',1)}"
    teks(docid,'id_dokumen');canonical=pengenal_ringkas(docid)
    wajib(docid==canonical,'ID_DOKUMEN_TIDAK_SAH',docid)
    return {'id_dokumen':docid,'tajuk':supplied.get('tajuk') or kind,'jenis_artifak':kind,'versi_skema':'1.6.0','versi':1,
        'status':'DRAF','kuasa_rujukan':'DICADANGKAN','masa_dicipta':waktu_utc_semasa(),'dicipta_oleh':'MODEL_LUARAN_BELUM_DIPERCAYAI',
        'gambaran_masukan':{'id_laluan':pakej['id_laluan'],'id_pakej_konteks':pakej['id_pakej'],'konteks_pakej_sha256':pakej['pakej_sha256'],
            'id_projek':pakej['id_projek'],'id_cabang':pakej['id_cabang'],'id_snapshot':pakej.get('id_snapshot'),
            'kapsul_sebelum_sha256':task.get('kapsul_sebelum_sha256'),
            'id_watak':task.get('id_watak',[]),
            'segmen_detik':seg.get('senarai_id_detik',[]),
            'urutan_detik_kontrak':task.get('urutan_detik_kontrak'),
            'versi_sumber':[{'laluan_fail':x['laluan_fail'],'sha256':x['sha256']} for x in pakej['senarai_sumber'] if x['laluan_fail']!='KONTEKS_DALAM_PERMINTAAN']},
        'asal_usul':[{'asal_respons_laluan_fail':relatif(asal_laluan_fail),'asal_respons_sha256':cincangan_sha256_fail(asal_laluan_fail)}],
        'kandungan':content,'ketidakpastian':muatan.get('ketidakpastian',[]),'belum_diputuskan_keputusan':muatan.get('belum_diputuskan_keputusan',[]),
        'cadangan_perubahan':muatan['cadangan_perubahan'],'cadangan_penyuntingan':muatan['cadangan_penyuntingan'],
        'laporan_pengesah':{'status':'TIDAK_JALANKAN','laporan_laluan_fail':None,'laporan_sha256':None,'id_proses':None,'subjek_sha256':None}}


def import_respons(respons_laluan_fail, konteks_laluan_fail, keluaran_laluan_fail=None, *, simpan=True):
    from storan_berjurnal import kunci_projek
    with kunci_projek():
        pakej=sahkan_pakej(baca_yaml(konteks_laluan_fail))
        raw=laluan_selamat(respons_laluan_fail,must_exist=True)
        original=raw.read_text(encoding='utf-8')
        cap=pakej['kontrak_keluaran']['peruntukan'];count,estimate=kira_unit(original,cap['unit'])
        wajib(not estimate,'WAJIB_KETAT_PEMBAHAGI_TOKEN',pakej['profil_model'])
        wajib(count<=cap['nilai_had_mutlak'],'KELUARAN_PERUNTUKAN_MELEBIHI',f"{count} > {cap['nilai_had_mutlak']}")
        payload=penguraian_watak_respons(original) if cap['unit']=='AKSARA' else penguraian_perkataan_respons(original)
        artifact=normalisasi_muatan(payload,pakej,raw)
        target=destinasi_draf(keluaran_laluan_fail or f"07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/{artifact['id_dokumen']}__v001.yaml")
        wajib(not target.exists(),'TOLAK_TULIS_GANTI',relatif(target))
        out=tulis_yaml_secara_atom(target,artifact,refuse_overwrite=True) if simpan else target
        return artifact,out,{'nilai':count,'unit':cap['unit'],'had_mutlak':cap['nilai_had_mutlak']}


def utama() -> int:
    penghurai = PenghuraiArahan(description='Import respons luaran, semak format dan kuatkuasakan had keluaran.')
    penghurai.add_argument('respons')
    penghurai.add_argument('--konteks', required=True)
    penghurai.add_argument('--keluaran')
    args = penghurai.parse_args()
    try:
        _artifak, ditulis, ukuran = import_respons(args.respons, args.konteks, args.keluaran)
    except (KegagalanPelaksanaan, OSError) as exc:
        print(str(exc))
        return 2
    print(relatif(ditulis))
    print(f"Keluaran: {ukuran['nilai']} {ukuran['unit']} / {ukuran['had_mutlak']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
