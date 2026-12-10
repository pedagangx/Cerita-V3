"""Semakan struktur dan penguncian menggunakan kelulusan pengarang terikat skop."""
from copy import deepcopy
from pathlib import Path
import yaml
from asas_pelaksanaan import (PenghuraiArahan,KegagalanPelaksanaan,baca_yaml,cincangan_json,
 cincangan_sha256_fail,cincangan_sha256_teks,relatif,laluan_selamat,waktu_utc_semasa,yaml_tekal,tulis_yaml_secara_atom)
from kontrak_v16 import wajib,sahkan_kandungan
from autoriti_kelulusan import sahkan_kelulusan,lejar_selepas,LEJAR
from storan_berjurnal import kunci_projek,urus_fail

def sahkan_kontrak(data):
 errors=[]
 if type(data) is not dict:return ['Artifak mesti objek']
 if type(data.get('versi')) is not int or data['versi']<1:errors.append('Versi mesti integer positif')
 from asas_pelaksanaan import pengenal_ringkas
 if type(data.get('id_dokumen')) is not str or pengenal_ringkas(data.get('id_dokumen',''))!=data.get('id_dokumen'):errors.append('ID dokumen tidak sah')
 metadata=baca_yaml('00_KAWALAN/SKEMA_METADATA_ARTIFAK.yaml')
 missing=set(metadata['wajib'])-set(data)
 if missing:errors.append('Metadata hilang: '+str(sorted(missing)))
 registry=baca_yaml('00_KAWALAN/DAFTAR_JENIS_ARTIFAK.yaml')['senarai_jenis'];kind=data.get('jenis_artifak');record=registry.get(kind)
 if not record or record.get('approvable') is not True:errors.append('Jenis tidak boleh dikunci: '+str(kind));return errors
 content=data.get('kandungan');schema=baca_yaml(record['skema'])
 if not isinstance(content,dict):return errors+['Kandungan mesti objek']
 missing=set(schema['medan_kandungan_wajib'])-set(content)
 if missing:errors.append('Kandungan hilang: '+str(sorted(missing)))
 for key in ('belum_diputuskan_keputusan','ketidakpastian'):
  if data.get(key):errors.append('Masih belum diputuskan: '+key)
 if kind in ('CADANGAN','PLOT_RINGKAS','PLOT_TERPERINCI','KONTRAK_ADEGAN','RANCANGAN_ADEGAN_INTIM'):
  try:sahkan_kandungan(content,kind,{'id_watak':data.get('gambaran_masukan',{}).get('id_watak',[])}, {})
  except KegagalanPelaksanaan as e:errors.append(str(e))
 if kind=='DRAF_PROSA' and (type(content.get('prosa')) is not str or not content['prosa'].strip()):errors.append('Prosa kosong/tidak sah')
 return errors

def semak_artifak(path):
 data=baca_yaml(path);wajib(type(data) is dict,'ARTIFAK_SKEMA_TIDAK_SAH','Objek diperlukan');errors=sahkan_kontrak(data)
 if data.get('status') not in ('DRAF','DALAM_SEMAKAN'):errors.append('Status bukan draf/semakan')
 for s in data.get('gambaran_masukan',{}).get('versi_sumber',[]):
  try:
   if cincangan_sha256_fail(s['laluan_fail'])!=s['sha256']:errors.append('Sumber lapuk: '+s['laluan_fail'])
  except KegagalanPelaksanaan:errors.append('Sumber hilang: '+s['laluan_fail'])
 if data.get('gambaran_masukan',{}).get('id_cabang')=='RINTIS':errors.append('Hasil rintis tidak boleh menjadi kanun projek')
 checks=[{'id_semak':'STRUKTUR_IDENTITI_KEPUTUSAN_SUMBER','status':'GAGAL' if errors else 'LULUS','butiran':errors}]
 report={'id_laporan':'SEMAK-'+cincangan_sha256_fail(path)[:16],'id_proses':'SEMAKAN_STRUKTUR_V16','subjek_laluan_fail':relatif(path),
  'subjek_sha256':cincangan_sha256_fail(path),'status':'GAGAL' if errors else 'LULUS','semakan':checks,'semakan_pengarang_masih_diperlukan':True,
  'batas':'Lulus struktur tidak mengesahkan mutu sastera atau semua fakta. Kelulusan bertandatangan mengesahkan versi dan skop keputusan manusia.'}
 report['laporan_sha256']=cincangan_json(report);return report

def laporan_sahkan_pengesah(source,path,required_process=None):
 supplied=baca_yaml(path);actual=semak_artifak(source)
 wajib(actual['status']=='LULUS','PENGESAH_LAPORAN_TIDAK_LULUS',actual['semakan'])
 wajib(supplied==actual,'PENGESAH_LAPORAN_TIDAK_SEPADAN','Jalankan semak-artifak pada versi semasa')
 if required_process:wajib(actual['id_proses']==required_process,'WAJIB_LAPORAN_SYARAT_KELULUSAN',required_process)
 return {'id_laporan':actual['id_laporan'],'laporan_laluan_fail':relatif(path),'laporan_sha256':actual['laporan_sha256'],'id_proses':actual['id_proses'],'subjek_sha256':actual['subjek_sha256'],'status':'LULUS'}

def skop_kunci(source,report_path,reviewer):
 p=laluan_selamat(source,must_exist=True);data=baca_yaml(p)
 wajib(p.parent==laluan_selamat('07_ARTIFAK/10_DALAM_SEMAKAN') and data.get('status')=='DALAM_SEMAKAN','SUMBER_PENGUNCIAN_TIDAK_SAH',relatif(p))
 verified=laporan_sahkan_pengesah(p,report_path,'SEMAKAN_STRUKTUR_V16')
 target=f"07_ARTIFAK/20_DILULUSKAN_DAN_DIKUNCI/{data['id_dokumen']}__v{data['versi']:03d}.yaml"
 from asas_pelaksanaan import pengenal_ringkas
 wajib(pengenal_ringkas(data['id_dokumen'])==data['id_dokumen'],'ID_DOKUMEN_TIDAK_SAH',data['id_dokumen'])
 return {'sumber':relatif(p),'sumber_sha256':cincangan_sha256_fail(p),'id_dokumen':data['id_dokumen'],'versi':data['versi'],
  'sasaran':target,'penyemak':reviewer,'laporan':verified}

def kunci_artifak(source,report_path,approval_path,reviewer):
 with kunci_projek():
  scope=skop_kunci(source,report_path,reviewer);approval=sahkan_kelulusan(approval_path,'KUNCI_ARTIFAK',scope,penyemak=reviewer)
  data=baca_yaml(source);raw=laluan_selamat(source).read_text(encoding='utf-8');target=scope['sasaran'];lockpath=target[:-5]+'.lock.yaml';at=waktu_utc_semasa()
  receipt={'id_kelulusan':approval['id_kelulusan'],'penyemak':reviewer,'skop_sha256':approval['skop_sha256']}
  metadata={'status':'DILULUSKAN_DAN_DIKUNCI','kuasa_rujukan':'KANON','diluluskan_oleh':reviewer,'tarikh_kelulusan':at,
   'laporan_pengesah':scope['laporan'],'rekod_kelulusan':receipt,'rekod_penguncian':lockpath}
  data.update(metadata)
  digest=cincangan_sha256_teks(yaml.safe_dump(data,sort_keys=False,allow_unicode=True));data['sha256']=digest
  lock={'id_kunci':'KUNCI-'+data['id_dokumen']+'-V'+str(data['versi']),'id_dokumen':data['id_dokumen'],'versi':data['versi'],
   'dikunci_laluan_fail':target,'sha256_bagi_sebelum_penguncian_muatan':digest,'rekod_kelulusan':receipt,'sumber_asal_teks':raw,
   'metadata_penguncian':metadata,'skop':scope,'kelulusan_bertandatangan':baca_yaml(approval_path),'diluluskan_pada':at}
  used=lejar_selepas(approval,{'tindakan':'KUNCI_ARTIFAK','artifak_sha256':digest,'sasaran':target})
  urus_fail({target:yaml.safe_dump(data,sort_keys=False,allow_unicode=True),lockpath:yaml_tekal(lock),LEJAR:yaml_tekal(used)},baharu=(target,lockpath))
  return laluan_selamat(target),laluan_selamat(lockpath)

def utama():
 ap=PenghuraiArahan(description=__doc__);ap.add_argument('sumber_rujukan');ap.add_argument('--penyemak',required=True)
 ap.add_argument('--sahkan',choices=['LULUSKAN']);ap.add_argument('--laporan-pengesah',required=True);ap.add_argument('--rekod-kelulusan');ap.add_argument('--skop-kelulusan',action='store_true');ap.add_argument('--keluaran');args=ap.parse_args()
 try:
  if args.skop_kelulusan:
   wajib(bool(args.keluaran),'KELUARAN_WAJIB','')
   tulis_yaml_secara_atom(args.keluaran,{'tindakan':'KUNCI_ARTIFAK','skop':skop_kunci(args.sumber_rujukan,args.laporan_pengesah,args.penyemak)},refuse_overwrite=True)
   print(args.keluaran)
  else:
   wajib(args.sahkan=='LULUSKAN' and args.rekod_kelulusan,'KELULUSAN_WAJIB','')
   for p in kunci_artifak(args.sumber_rujukan,args.laporan_pengesah,args.rekod_kelulusan,args.penyemak):print(relatif(p))
 except (KegagalanPelaksanaan,OSError) as e:print(e);return 2
 return 0
