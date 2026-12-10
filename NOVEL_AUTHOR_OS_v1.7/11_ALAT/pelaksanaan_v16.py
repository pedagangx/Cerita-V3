"""Perintah operasi v1.6: pemeriksaan, skop kelulusan dan pemulihan."""
import argparse
from asas_pelaksanaan import KegagalanPelaksanaan,baca_yaml,tulis_yaml_secara_atom,yaml_tekal,relatif,laluan_selamat,cincangan_json
from kontrak_v16 import wajib
from storan_berjurnal import kunci_projek

def utama(argv=None):
 p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
 for name in ('kesediaan','pulihkan','bina-semula'):s.add_parser(name)
 q=s.add_parser('semak-artifak');q.add_argument('fail');q.add_argument('--keluaran',required=True)
 q=s.add_parser('skop-kunci');q.add_argument('fail');q.add_argument('--laporan',required=True);q.add_argument('--penyemak',required=True);q.add_argument('--keluaran',required=True)
 q=s.add_parser('skop-transaksi');q.add_argument('fail');q.add_argument('--keluaran',required=True)
 q=s.add_parser('skop-asas');q.add_argument('--masa',required=True);q.add_argument('--keluaran',required=True)
 q=s.add_parser('mulakan-asas');q.add_argument('--masa',required=True);q.add_argument('--kelulusan',required=True)
 q=s.add_parser('cari-petikan');q.add_argument('kueri');q.add_argument('--had',type=int,default=10)
 q=s.add_parser('daftar-peristiwa');q.add_argument('fail')
 a=p.parse_args(argv)
 try:
  with kunci_projek():
   if a.cmd=='kesediaan':
    from memori_naratif import kesediaan
    result=kesediaan()
   elif a.cmd=='pulihkan':
    from storan_berjurnal import pulihkan
    result=pulihkan()
   elif a.cmd=='bina-semula':
    from memori_naratif import bina_semula
    replay=bina_semula();diff=[x for x in replay if replay[x]!=baca_yaml(x)]
    result={'status':'LULUS' if not diff else 'GAGAL','fail_tidak_sepadan':diff,'bilangan_fail':len(replay),'mod':'BANDING_TANPA_MENULIS'}
   elif a.cmd=='semak-artifak':
    from penguncian_v16 import semak_artifak
    result=semak_artifak(a.fail)
   elif a.cmd=='skop-kunci':
    from penguncian_v16 import skop_kunci
    result={'tindakan':'KUNCI_ARTIFAK','skop':skop_kunci(a.fail,a.laporan,a.penyemak)}
   elif a.cmd=='skop-transaksi':
    from transaksi_v16 import skop_kelulusan
    result={'tindakan':'TRANSAKSI_KEADAAN','skop':skop_kelulusan(a.fail)}
   elif a.cmd=='skop-asas':
    from keadaan_asas import skop_asas
    result={'tindakan':'ASAS_KEADAAN','skop':skop_asas(a.masa)}
   elif a.cmd=='mulakan-asas':
    from keadaan_asas import mulakan
    result=mulakan(a.masa,a.kelulusan)
   elif a.cmd=='cari-petikan':
    from katalog_rujukan import cari
    wajib(1<=a.had<=50,'HAD_TIDAK_SAH',a.had);result=cari(a.kueri,a.had)
   else:
    from memori_naratif import masa_iso
    from transaksi_v16 import CADANGAN
    from storan_berjurnal import urus_fail
    event=baca_yaml(a.fail);required={'id_peristiwa','status','mula_pada','artifak_sumber','perubahan_keadaan'}
    wajib(type(event) is dict and set(event)==required and event['status']=='DICADANGKAN','PERISTIWA_SKEMA_TIDAK_SAH','')
    masa_iso(event['mula_pada']);registry=baca_yaml(CADANGAN)
    wajib(not any(x['id_peristiwa']==event['id_peristiwa'] for x in registry['peristiwa']),'PERISTIWA_PENDUA',event['id_peristiwa'])
    registry['peristiwa'].append(event);urus_fail({CADANGAN:yaml_tekal(registry)})
    result={'status':'DICADANGKAN','id_peristiwa':event['id_peristiwa'],'keadaan_kanun_berubah':False}
   if hasattr(a,'keluaran'):
    out=laluan_selamat(a.keluaran);root=laluan_selamat('09_REKOD/LAPORAN_PELAKSANAAN')
    wajib(out.parent==root and out.suffix=='.yaml','DESTINASI_LAPORAN_TIDAK_SAH',a.keluaran)
    tulis_yaml_secara_atom(out,result,refuse_overwrite=True);print(relatif(out))
   print(yaml_tekal(result))
   return 2 if isinstance(result,dict) and result.get('status')=='GAGAL' else 0
 except (KegagalanPelaksanaan,OSError) as e:print(e);return 2

if __name__=='__main__':raise SystemExit(utama())
