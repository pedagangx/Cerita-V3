"""Transaksi keadaan berkelulusan; kod, enjin dan kanun mentah dilindungi."""
from copy import deepcopy
from asas_pelaksanaan import (PenghuraiArahan,KegagalanPelaksanaan,baca_yaml,baca_medan_bersarang,
 tetapkan_medan_bersarang,cincangan_json,cincangan_sha256_fail,cincangan_sha256_teks,
 laluan_selamat,relatif,waktu_utc_semasa,yaml_tekal,tulis_yaml_secara_atom)
from kontrak_v16 import wajib,objek,senarai,teks,medan_dikenali
from storan_berjurnal import kunci_projek,urus_fail
from autoriti_kelulusan import sahkan_kelulusan,lejar_selepas,LEJAR
from pencari_artifak import azam_artifak
JURNAL_LALUAN_FAIL='09_REKOD/JURNAL_URUS_NIAGA.yaml'
PERISTIWA='05_KEADAAN/LEJAR_PERISTIWA.yaml'
CADANGAN='05_KEADAAN/DAFTAR_PERISTIWA_DICADANGKAN.yaml'

def dilindungi_sasaran(path):
 return relatif(path) not in baca_yaml('00_KAWALAN/SASARAN_TRANSAKSI_V16.yaml')['medan_dibenarkan']

def peristiwa_sah(spec):
 proposals=baca_yaml(CADANGAN)['peristiwa'];ids=[x['id_peristiwa'] for x in proposals]
 wajib(len(ids)==len(set(ids)),'CADANGAN_PERISTIWA_PENDUA','')
 registry={x['id_peristiwa']:x for x in proposals};already={x['id_peristiwa'] for x in baca_yaml(PERISTIWA)['peristiwa']}
 grouped={}
 for change in spec['perubahan_keadaan']:grouped.setdefault(change['id_peristiwa'],[]).append(change)
 result=[]
 for event_id,changes in grouped.items():
  event=registry.get(event_id)
  wajib(event is not None and event.get('status')=='DICADANGKAN','PERISTIWA_TIDAK_BERDAFTAR',event_id)
  wajib(event_id not in already,'PERISTIWA_TELAH_DIMUKTAMADKAN',event_id)
  wajib(cincangan_json(event.get('perubahan_keadaan'))==cincangan_json(changes),'SKOP_PERISTIWA_TIDAK_SEPADAN',event_id)
  source=objek(event.get('artifak_sumber'),'artifak_sumber');resolved=azam_artifak(source.get('id_dokumen'),source.get('versi'))
  wajib(all(x['artifak_sumber']==source for x in changes),'SUMBER_PERISTIWA_TIDAK_SEPADAN',event_id)
  from memori_naratif import masa_iso
  masa_iso(event.get('mula_pada'))
  result.append({**deepcopy(event),'artifak_sumber_sha256':resolved['sha256']})
 return result

def sahkan_spesifikasi(spec):
 objek(spec,'spesifikasi');medan_dikenali(spec,{'id_urus_niaga','versi_asas','perubahan_keadaan'},'spesifikasi')
 teks(spec.get('id_urus_niaga'),'id_urus_niaga')
 changes=senarai(spec.get('perubahan_keadaan'),'perubahan_keadaan');wajib(bool(changes),'WAJIB_URUS_NIAGA_PERUBAHAN_KEADAAN','')
 bases=senarai(spec.get('versi_asas'),'versi_asas');base={}
 for item in bases:
  objek(item,'versi_asas');medan_dikenali(item,{'laluan_fail','sha256'},'versi_asas')
  path=relatif(item['laluan_fail']);wajib(path not in base,'ASAS_PENDUA',path);base[path]=item['sha256']
 allowed=baca_yaml('00_KAWALAN/SASARAN_TRANSAKSI_V16.yaml')['medan_dibenarkan']
 before={};after={};hashes={};seen_ids=set();seen_fields=set()
 for change in changes:
  objek(change,'perubahan');required={'id_perubahan','id_peristiwa','laluan_sasaran','laluan_json','sebelum','selepas','sebab','artifak_sumber'}
  wajib(set(change)==required,'SKEMA_PERUBAHAN_TIDAK_SAH',set(change))
  for field in ('id_perubahan','id_peristiwa','laluan_sasaran','laluan_json','sebab'):teks(change[field],field)
  path=relatif(change['laluan_sasaran']);field=change['laluan_json']
  wajib(path in allowed and field.split('.')[0] in allowed[path],'DILINDUNGI_URUS_NIAGA_SASARAN',path+'::'+field)
  wajib(change['id_perubahan'] not in seen_ids and (path,field) not in seen_fields,'PERUBAHAN_PENDUA',field)
  seen_ids.add(change['id_perubahan']);seen_fields.add((path,field))
  digest=cincangan_sha256_fail(path);wajib(base.get(path)==digest,'ASAS_CINCANGAN_TIDAK_SEPADAN',path)
  if path not in before:before[path]=baca_yaml(path);after[path]=deepcopy(before[path]);hashes[path]=digest
  marker=object();old=baca_medan_bersarang(after[path],field,marker)
  wajib(old is not marker and cincangan_json(old)==cincangan_json(change['sebelum']),'PERUBAHAN_KEADAAN_SEBELUM_TIDAK_SEPADAN',field)
  wajib(type(old) is type(change['selepas']) or old is None,'JENIS_PERUBAHAN_TIDAK_SEPADAN',field)
  if path=='05_KEADAAN/MEMORI_EPISOD.yaml':
   wajib(field=='peristiwa' and change['selepas'][:len(old)]==old,'SEJARAH_MEMORI_DIUBAH',field)
  tetapkan_medan_bersarang(after[path],field,change['selepas'])
 wajib(set(base)==set(before),'VERSI_ASAS_SKOP_TIDAK_SEPADAN','')
 events=peristiwa_sah(spec)
 from memori_naratif import sahkan_keadaan,masa_iso
 for path,data in after.items():sahkan_keadaan(path,data)
 history=baca_yaml(PERISTIWA)['peristiwa']
 initial=baca_yaml('05_KEADAAN/ASAS_KEADAAN.yaml')
 last=history[-1]['mula_pada'] if history else initial.get('skop',{}).get('masa_awal')
 for event in events:
  if last:wajib(masa_iso(event['mula_pada'])>=masa_iso(last),'PERISTIWA_MASA_MUNDUR',event['id_peristiwa'])
  last=event['mula_pada']
 return before,after,hashes

def skop_kelulusan(path):
 spec=baca_yaml(path);before,after,hashes=sahkan_spesifikasi(spec)
 return {'spesifikasi_sha256':cincangan_sha256_fail(path),'spesifikasi':spec,
  'sumber_peristiwa':peristiwa_sah(spec),
  'asas':hashes,'sasaran_selepas':{p:cincangan_json(d) for p,d in after.items()}}

def simulasi(path):
 with kunci_projek():
  scope=skop_kelulusan(path)
  report={'id_laporan':'TX-SIMULASI-'+scope['spesifikasi']['id_urus_niaga'],'versi_skema':'1.6.0','status':'LULUS','mod':'SIMULASI','tindakan':'TRANSAKSI_KEADAAN','skop':scope,'masa_dicipta':waktu_utc_semasa()}
  report['laporan_sha256']=cincangan_json(report);return report

def laksanakan(path,token_kelulusan):
 with kunci_projek():
  project=baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml');wajib(project.get('benarkan_pemuktamadan_kanon') is True,'KANON_DIMATIKAN','')
  from memori_naratif import kesediaan
  ready=kesediaan();wajib(ready['sedia_kanun'],'KEADAAN_BELUM_SEDIA',ready['kekurangan'])
  spec=baca_yaml(path);before,after,hashes=sahkan_spesifikasi(spec);scope=skop_kelulusan(path)
  approval=sahkan_kelulusan(token_kelulusan,'TRANSAKSI_KEADAAN',scope)
  journal=baca_yaml(JURNAL_LALUAN_FAIL)
  wajib(not any(x.get('id_urus_niaga')==spec['id_urus_niaga'] and x.get('status')=='LULUS' for x in journal.get('entri',[])),'TRANSAKSI_TELAH_DIMUKTAMADKAN',spec['id_urus_niaga'])
  event_log=baca_yaml(PERISTIWA)
  for event in peristiwa_sah(spec):
   event.update(status='DIMUKTAMADKAN',id_kelulusan=approval['id_kelulusan'],id_urus_niaga=spec['id_urus_niaga'],dimuktamadkan_pada=waktu_utc_semasa(),skop_kelulusan=scope,kelulusan_bertandatangan=baca_yaml(token_kelulusan));event_log['peristiwa'].append(event)
  updates={p:yaml_tekal(v) for p,v in after.items()}
  report={'id_laporan':'TX-LAKSANAKAN-'+spec['id_urus_niaga'],'versi_skema':'1.6.0','id_urus_niaga':spec['id_urus_niaga'],'status':'LULUS','mod':'LAKSANAKAN','masa_dicipta':waktu_utc_semasa(),'id_kelulusan':approval['id_kelulusan'],
   'sasaran_senarai_nilai_cincangan_sebelum':hashes,'sasaran_senarai_nilai_cincangan_selepas':{p:cincangan_sha256_teks(t) for p,t in updates.items()},'status_gulung_balik':'JURNAL_TAHAN_GANGGUAN'}
  report['laporan_sha256']=cincangan_json(report);journal.setdefault('entri',[]).append(report)
  updates.update({PERISTIWA:yaml_tekal(event_log),JURNAL_LALUAN_FAIL:yaml_tekal(journal),LEJAR:yaml_tekal(lejar_selepas(approval,{'tindakan':'TRANSAKSI_KEADAAN','id_urus_niaga':spec['id_urus_niaga']}))})
  urus_fail(updates);return report

def utama():
 ap=PenghuraiArahan(description=__doc__);ap.add_argument('spesifikasi');mod=ap.add_mutually_exclusive_group(required=True)
 mod.add_argument('--simulasi',action='store_true');mod.add_argument('--laksanakan',action='store_true');mod.add_argument('--skop-kelulusan',action='store_true')
 ap.add_argument('--token-kelulusan',help='Fail kelulusan bertandatangan');ap.add_argument('--keluaran',required=True);args=ap.parse_args()
 try:
  wajib(not laluan_selamat(args.keluaran).exists(),'TOLAK_TULIS_GANTI',args.keluaran)
  if args.skop_kelulusan:report={'tindakan':'TRANSAKSI_KEADAAN','skop':skop_kelulusan(args.spesifikasi)}
  else:report=simulasi(args.spesifikasi) if args.simulasi else laksanakan(args.spesifikasi,args.token_kelulusan or '')
  tulis_yaml_secara_atom(args.keluaran,report,refuse_overwrite=True)
 except (KegagalanPelaksanaan,OSError) as e:print(e);return 2
 print(args.keluaran);return 0

if __name__=='__main__':raise SystemExit(utama())
