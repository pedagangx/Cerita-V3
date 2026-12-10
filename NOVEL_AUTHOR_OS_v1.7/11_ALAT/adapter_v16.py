"""Pertukaran fail manual dengan titik semak dan penulisan bertransaksi."""
from copy import deepcopy
from pathlib import Path
from asas_pelaksanaan import (PenghuraiArahan,KegagalanPelaksanaan,baca_yaml,relatif,laluan_selamat,
 cincangan_sha256_fail,cincangan_sha256_teks,waktu_utc_semasa,yaml_tekal)
from kontrak_v16 import wajib,sahkan_pakej
from storan_berjurnal import kunci_projek,urus_fail
from pembina_pakej_konteks import bina_konteks_pakej
from penyusun_arahan import render_arahan
from penghurai_dan_pembaik_respons import import_respons
TITIK_SEMAK_LALUAN_FAIL='05_KEADAAN/KEADAAN_TITIK_SEMAK_PELAKSANAAN.yaml'
MODEL_REKOD_LALUAN_FAIL='09_REKOD/REKOD_PELAKSANAAN_MODEL.yaml'
KONTEKS_LEJAR_LALUAN_FAIL='05_KEADAAN/LEJAR_ASAL_USUL_KONTEKS.yaml'

def jalankan_id_untuk(pakej):return 'JALANKAN-'+pakej['id_cabang']+'-'+pakej['id_pakej']

def dasar_semakan_awal(path):
 d=baca_yaml(path).get('dasar_penyedia',{})
 wajib(d.get('tugas_dibenarkan') is True and d.get('pintasan_diminta') is not True and d.get('penyedia') and d.get('disemak_oleh'),'DASAR_PENYEDIA_BELUM_DISAHKAN','')

def keadaan_baharu(pakej,digest,status,path=None,artifact=None,semakan_dijangka=None):
 state=baca_yaml(TITIK_SEMAK_LALUAN_FAIL);runs=state.setdefault('aktif_pelaksanaan',[]);runid=jalankan_id_untuk(pakej)
 old=next((x for x in runs if x['id_jalankan']==runid),None)
 if old:
  wajib(old['konteks_pakej_sha256']==pakej['pakej_sha256'] and old['id_tugas']==pakej.get('tugas',{}).get('id_tugas'),'TITIK_SEMAK_IDENTITI_BERCANGGAH',runid)
  wajib(semakan_dijangka is None or semakan_dijangka==old['semakan'],'TITIK_SEMAK_VERSI_LAPUK',runid)
  wajib(old['status']=='MENUNGGU_RESPONS' and status=='RESPONS_DIIMPORT','TITIK_SEMAK_TRANSISI_TIDAK_SAH',old['status']+' -> '+status)
  wajib(old['arahan_sha256']==digest,'TITIK_SEMAK_ARAHAN_BERUBAH',runid)
 else:
  wajib(status=='MENUNGGU_RESPONS' and semakan_dijangka in (None,0),'TITIK_SEMAK_PERMULAAN_TIDAK_SAH',status)
 record={'id_jalankan':runid,'id_tugas':pakej.get('tugas',{}).get('id_tugas'),'id_laluan':pakej['id_laluan'],
  'id_cabang':pakej['id_cabang'],'id_snapshot':pakej.get('id_snapshot'),'konteks_pakej_sha256':pakej['pakej_sha256'],'arahan_sha256':digest,
  'status':status,'semakan':(old or {}).get('semakan',0)+1,'artifak_laluan_fail':path,
  'kapsul_sambungan':(artifact or {}).get('kandungan',{}).get('kapsul_sambungan',{}),'masa_dikemas_kini':waktu_utc_semasa(),
  'terakhir_selesai_segmen':pakej['kontrak_keluaran']['segmen'].get('indeks',1) if status=='RESPONS_DIIMPORT' else 0}
 if old:runs[runs.index(old)]=record
 else:runs.append(record)
 state.setdefault('sejarah',[]).append(deepcopy(record));return state

def upsert_titik_semak(pakej,digest,status,artifak_laluan_fail=None,artifak=None,semakan_dijangka=None):
 with kunci_projek():
  state=keadaan_baharu(pakej,digest,status,artifak_laluan_fail,artifak,semakan_dijangka)
  urus_fail({TITIK_SEMAK_LALUAN_FAIL:yaml_tekal(state)})

def _model(pakej,digest,status,path=None):
 record=baca_yaml(MODEL_REKOD_LALUAN_FAIL)
 record.setdefault('entri',[]).append({'id_jalankan':jalankan_id_untuk(pakej),'pada':waktu_utc_semasa(),'id_penyesuai':'MANUAL_FAIL_PERTUKARAN',
  'konteks_pakej_sha256':pakej['pakej_sha256'],'arahan_sha256':digest,'status_hasil':status,'artifak_laluan_fail':path})
 return record

def _asal(pakej):
 ledger=baca_yaml(KONTEKS_LEJAR_LALUAN_FAIL)
 for source in pakej['senarai_sumber']:
  ledger.setdefault('entri',[]).append({'id_pakej':pakej['id_pakej'],'konteks_sha256':pakej['pakej_sha256'],
   'laluan_sumber':source['laluan_fail'],'sumber_rujukan_sha256':source['sha256'],'pemilihan':source['pemilihan'],'sebab':source['sebab'],'dimuatkan':True})
 for dropped in pakej['konteks_senarai']['tidak_diketahui_senarai_sumber']:
  ledger.setdefault('entri',[]).append({'id_pakej':pakej['id_pakej'],'dimuatkan':False,**dropped})
 return ledger

def sediakan(permintaan,direktori_keluaran,profil=None):
 with kunci_projek():
  dasar_semakan_awal(permintaan)
  packet=bina_konteks_pakej(permintaan,profil);sahkan_pakej(packet)
  directory=laluan_selamat(direktori_keluaran)
  roots=[laluan_selamat('12_RINTIS/pelaksanaan'),laluan_selamat('07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN')]
  wajib(any(root==directory or root in directory.parents for root in roots),'DESTINASI_PAKEJ_TIDAK_SAH',relatif(directory))
  context=directory/'pakej_konteks.yaml';prompt=directory/'arahan.md';text=render_arahan(packet);digest=cincangan_sha256_teks(text)
  state=keadaan_baharu(packet,digest,'MENUNGGU_RESPONS')
  changes={relatif(context):yaml_tekal(packet),relatif(prompt):text,TITIK_SEMAK_LALUAN_FAIL:yaml_tekal(state),
   KONTEKS_LEJAR_LALUAN_FAIL:yaml_tekal(_asal(packet)),MODEL_REKOD_LALUAN_FAIL:yaml_tekal(_model(packet,digest,'MENUNGGU_RESPONS'))}
  urus_fail(changes,baharu=(relatif(context),relatif(prompt)));return context,prompt

def terima_respons(context_path,response_path,output=None):
 with kunci_projek():
  packet=sahkan_pakej(baca_yaml(context_path));prompt=laluan_selamat(context_path).parent/'arahan.md'
  digest=cincangan_sha256_fail(prompt)
  artifact,path,measure=import_respons(response_path,context_path,output,simpan=False)
  state=keadaan_baharu(packet,digest,'RESPONS_DIIMPORT',relatif(path),artifact)
  urus_fail({relatif(path):yaml_tekal(artifact),TITIK_SEMAK_LALUAN_FAIL:yaml_tekal(state),
   MODEL_REKOD_LALUAN_FAIL:yaml_tekal(_model(packet,digest,'RESPONS_DIIMPORT',relatif(path)))},baharu=(relatif(path),))
  return artifact,path,measure

def rekod_import(context_path,response_path,path,measure):
 with kunci_projek():
  packet=sahkan_pakej(baca_yaml(context_path));artifact=baca_yaml(path);digest=cincangan_sha256_fail(laluan_selamat(context_path).parent/'arahan.md')
  state=keadaan_baharu(packet,digest,'RESPONS_DIIMPORT',relatif(path),artifact)
  urus_fail({TITIK_SEMAK_LALUAN_FAIL:yaml_tekal(state),MODEL_REKOD_LALUAN_FAIL:yaml_tekal(_model(packet,digest,'RESPONS_DIIMPORT',relatif(path)))})

def utama():
 ap=PenghuraiArahan(description=__doc__);sub=ap.add_subparsers(dest='perintah',required=True)
 prepare=sub.add_parser('sediakan');prepare.add_argument('permintaan');prepare.add_argument('--direktori-keluaran',required=True);prepare.add_argument('--profil')
 imp=sub.add_parser('import');imp.add_argument('respons');imp.add_argument('--konteks',required=True);imp.add_argument('--keluaran');args=ap.parse_args()
 try:
  if args.perintah=='sediakan':
   for p in sediakan(args.permintaan,args.direktori_keluaran,args.profil):print(relatif(p))
  else:
   _,p,m=terima_respons(args.konteks,args.respons,args.keluaran);print(relatif(p));print(m)
 except (KegagalanPelaksanaan,OSError) as e:print(e);return 2
 return 0
