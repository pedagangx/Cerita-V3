"""Pengaktifan keadaan awal secara nyata, melalui satu kelulusan pengarang."""
from copy import deepcopy
from asas_pelaksanaan import baca_yaml,cincangan_json,cincangan_sha256_fail,yaml_tekal,waktu_utc_semasa
from kontrak_v16 import wajib
from autoriti_kelulusan import sahkan_kelulusan,lejar_selepas,LEJAR
from storan_berjurnal import kunci_projek,urus_fail
from memori_naratif import ASAS,masa_iso,STATE

def skop_asas(masa):
 initial=baca_yaml(ASAS)
 wajib(initial.get('status')=='BELUM_DISAHKAN','ASAS_TELAH_DISAHKAN','Gunakan migrasi berversi untuk asas baharu')
 paths=list(dict.fromkeys(STATE+list(baca_yaml('00_KAWALAN/SASARAN_TRANSAKSI_V16.yaml')['medan_dibenarkan'])))
 data={p:baca_yaml(p) for p in paths};data['05_KEADAAN/JAM_INDUK.yaml']['kanonik_datetime']=masa_iso(masa).isoformat()
 return {'masa_awal':masa_iso(masa).isoformat(),'id_snapshot':'ASAS-'+cincangan_json(data)[:16],
  'keadaan':data,'asas_sebelum':{p:cincangan_sha256_fail(p) for p in paths+[ASAS,'05_KEADAAN/KEADAAN_PROJEK.yaml']},
  'pengakuan':'Pengarang menyemak keadaan awal, termasuk senarai kosong. Ini tidak mengesahkan kunci artifak warisan.'}

def mulakan(masa,kelulusan):
 with kunci_projek():
  scope=skop_asas(masa);approval=sahkan_kelulusan(kelulusan,'ASAS_KEADAAN',scope)
  initial={'versi':'1.6.0','status':'DILULUSKAN','id_snapshot':scope['id_snapshot'],'id_kelulusan':approval['id_kelulusan'],
   'keadaan':scope['keadaan'],'masa_disahkan':waktu_utc_semasa(),'skop':scope,'kelulusan_bertandatangan':baca_yaml(kelulusan)}
  project=baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml');project.update(fasa_projek='PENGHASILAN',benarkan_penjanaan_prosa=True,benarkan_pemuktamadan_kanon=True,keputusan_yang_menghalang=[])
  used=lejar_selepas(approval,{'tindakan':'ASAS_KEADAAN','asas_sha256':cincangan_json(initial)})
  changes={p:yaml_tekal(v) for p,v in scope['keadaan'].items()}
  changes.update({ASAS:yaml_tekal(initial),'05_KEADAAN/KEADAAN_PROJEK.yaml':yaml_tekal(project),LEJAR:yaml_tekal(used)})
  urus_fail(changes);return {'status':'SEDIA_KANUN','id_snapshot':initial['id_snapshot']}
