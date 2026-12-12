#!/usr/bin/env python3
"""Regresi neutral dalam salinan sementara; tidak meminda kanun projek sebenar."""
import copy,glob,json,os,shutil,subprocess,sys,tempfile,unittest,uuid,zipfile
from pathlib import Path
from datetime import datetime,timedelta,timezone
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'11_ALAT'))
import asas_pelaksanaan as a
from asas_pelaksanaan import KegagalanPelaksanaan as Failure
from pembina_pakej_konteks import bina_konteks_pakej as build
from kontrak_v16 import sahkan_pakej,hash_pakej,sahkan_kandungan,skema_jenis
from penghurai_dan_pembaik_respons import import_respons,MULA,TAMAT
from penyusun_arahan import render_arahan
from penguncian_v16 import semak_artifak,skop_kunci,kunci_artifak
from autoriti_kelulusan import bait,sahkan_kelulusan,KUNCI,LEJAR
from pencari_artifak import azam_artifak,azam_rujukan
from kitar_hayat_artifak import peralihan
from keadaan_asas import skop_asas,mulakan
from memori_naratif import snapshot,kesediaan,bina_semula,masa_iso
from adapter_v16 import sediakan,terima_respons,upsert_titik_semak,keadaan_baharu,TITIK_SEMAK_LALUAN_FAIL
from transaksi_v16 import simulasi,laksanakan,skop_kelulusan,CADANGAN,PERISTIWA
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
TEST='12_RINTIS/pelaksanaan/UT-V16'
DRAFT='07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN'
REVIEW='07_ARTIFAK/10_DALAM_SEMAKAN'
REPORT='09_REKOD/LAPORAN_PELAKSANAAN'
BASE=None

def write(p,data):
 path=ROOT/p;path.parent.mkdir(parents=True,exist_ok=True)
 path.write_text(data if isinstance(data,str) else a.yaml_tekal(data),encoding='utf-8');return p

def base_request(route='LALUAN-RINTIS-PERCUBAAN'):
 r=a.baca_yaml('12_RINTIS/PROJEK_RINTIS_MINIMUM/permintaan_konteks.yaml')
 r['id_pakej']='UT-CTX';r['id_permintaan']='UT-REQ';r['id_laluan']=route
 from kontrak_v16 import JENIS_LALUAN
 r['jenis_sasaran_artifak']=JENIS_LALUAN.get(route,'SEGMEN_PROSA')
 r['tugas'].update(id_tugas='UT-TASK',tujuan='Cari kunci perpustakaan.',masa='2000-01-02T12:00:00+08:00',id_watak=['C01','C02'],pov='C01')
 return r

def content(kind,task=None,seg=None):
 d={k:{'teks':'Maklumat neutral','senarai':[],'objek':{},'positif':1,'boolean':False}[v] for k,v in skema_jenis(kind)['medan'].items()}
 if task:
  for k in d:
   if k in task:d[k]=task[k]
 if kind=='PLOT_TERPERINCI':d['id_sumber_rujukan_ringkas_plot']='UT-PLOT'
 if kind=='KONTRAK_ADEGAN':
  d.update(id_adegan='SC01',id_bab='CH01',urutan_adegan=1,sudut_pandangan_watak='C01',mula_pada='2000-01-02T12:00:00+08:00',id_lokasi='LOK-UJI',detik_peta=[{'id_detik':x,'tujuan':'Semak buku.'} for x in ['B01','B02','B03']],keputusan_takwim={'guna':'tiada','sebab':'hari biasa'})
 if kind=='SEGMEN_PROSA':
  d.update(indeks_segmen=seg['indeks'],senarai_id_detik=seg['senarai_id_detik'],segmen_terakhir=seg['segmen_terakhir'],segmen_prosa='Maya menutup buku itu. Dia memandang pintu perpustakaan.')
 return d

def payload(packet):
 kind=packet['kontrak_keluaran']['jenis_artifak'];seg=packet['kontrak_keluaran']['segmen']
 cap={'id_detik_terakhir':seg['senarai_id_detik'][-1],'permulaan_segmen_seterusnya':'Maya berdiri.','tindakan_belum_selesai':[]} if kind=='SEGMEN_PROSA' else {}
 return {'artifak':{'id_dokumen':'UT-HASIL','tajuk':'Ujian neutral','jenis_artifak':kind,'kandungan':content(kind,packet['tugas'],seg)},'kapsul_sambungan':cap,'cadangan_perubahan':[],'ketidakpastian':[],'cadangan_penyuntingan':[],'belum_diputuskan_keputusan':[]}

def response(d):return MULA+'\n'+a.yaml_tekal(d)+TAMAT+'\n'

class Regresi(unittest.TestCase):
 def test_V170_irama_diagnostik_tanpa_sasaran(self):
  from pelaksana_audit_mutu import nilai
  text='Maya membaca. Dia berhenti. Dia bertanya. '
  subject={'kandungan':{'segmen_prosa':text*5}}
  ok,details=nilai({'id_semak':'irama_ayat_aliran','jenis':'IRAMA_AYAT','laluan_fail':'kandungan.segmen_prosa'},subject,{}, {},'12_RINTIS/BACA_DAHULU.md','dummy')
  self.assertTrue(ok)
  self.assertIn('median=',details)
 def test_V170_laporan_bahasa_memuat_irama(self):
  from penyemak_bahasa_melayu import jalankan_melayu_jaminan_mutu
  report=jalankan_melayu_jaminan_mutu(write(TEST+'/irama-v170.txt','Maya mencari surat itu. Dia mencapainya di tepi meja.'))
  self.assertEqual(report['ukuran']['irama_naratif']['bilangan_ayat'],2)
 def test_RC2_irama_lokasi(self):
  from kraf_rc2 import irama_perenggan
  prosa='Maya memandang kerusi kosong itu. Dia melipat kain di ribanya. Dia meletakkannya di atas meja.'
  self.assertIn('Perenggan 2',irama_perenggan('Petang itu Maya mencari surat terakhir yang pernah diterimanya daripada ibunya.\n\n'+prosa)[0])
 def test_RC2_dialog_dan_penegasan(self):
  from kraf_rc2 import irama_perenggan
  self.assertEqual(irama_perenggan('“Apa?” “Sekarang?” “Mengapa?” Maya mendiamkan diri sementara kereta itu perlahan-lahan meninggalkan halaman rumahnya. Cukuplah.'),[])
 def test_RC2_amaran_bahasa(self):
  from penyemak_bahasa_melayu import jalankan_melayu_jaminan_mutu
  report=jalankan_melayu_jaminan_mutu(write(TEST+'/rentak.txt','Maya mengangkat cawan itu. Dia menahan nafas sebentar. Dia memandang tangan Idris.'))
  self.assertIn('IRAMA_BERPOTONG',[x['id_semak'] for x in report['dapatan']])
 def test_RC2_memori_episod(self):
  from memori_naratif import snapshot
  path='05_KEADAAN/MEMORI_EPISOD.yaml'
  events=[dict(id=str(i),pada=f'2000-01-0{i+1}T10:00:00+08:00',urutan=i,cabang='LAIN' if i==1 else 'UTAMA',pemilik='C02' if i==2 else 'C01',tentang='C02',ingatan='Surat',sumber='SC01',perubahan={}) for i in range(5)]
  write(path,{'peristiwa':events})
  data=snapshot(dict(id_watak=['C01','C02'],pov='C01',masa='2000-01-03T12:00:00+08:00'),prosa=True)
  selected=next(s for s in data if s['laluan_fail']==path)
  self.assertEqual([e['id'] for e in selected['kandungan']['ingatan']],['0'])
 def intim_rc2(self):
  r=base_request('LALUAN-KEINTIMAN-ADEGAN')
  r['pemilih_sumber']={}
  r['pengaktifan_bendera']={}
  r['fokus_deria']=['posisi','audio']
  r['id_posisi']='PF08'
  r['kelayakan']=dict(semua_rekaan=True,minimum_umur=30,keupayaan_membuat_keputusan_jelas=True,aktif_khusus_persetujuan=True,paksaan_tidak_hadir=True,dilarang_tidak_hadir=True,mutlak_had_tidak_hadir=True,brek=0)
  return r
 def test_RC2_kelayakan(self):
  r=self.intim_rc2();r['kelayakan']['aktif_khusus_persetujuan']=False
  self.blocked(r)
 def test_RC2_pelan_dua_pov(self):
  from kraf_rc2 import KAMERA,ARKA
  p,cp=self.packet(self.intim_rc2());d=payload(p);c=d['artifak']['kandungan']
  self.assertIn('tafsiran_emosi',render_arahan(p))
  src=next(s['kandungan'] for s in p['senarai_sumber'] if 'RUJUKAN_KEDUDUKAN_TUBUH' in s['laluan_fail'])
  self.assertIn('PF08',src);self.assertNotIn('### PF09',src)
  c['kamera_detik']=[{**dict.fromkeys(KAMERA,'Rujuk cawan'), 'pov':who,'pasangan':other,'id_detik':who} for who,other in [('C01','C02'),('C02','C01')]]
  self.rejected(lambda:self.import_payload(p,cp,d),'ARKA_PESERTA')
  c['arka_watak']=[{**dict.fromkeys(ARKA,'Maya bertanya dahulu.'),'watak':who} for who in ['C01','C02']]
  out,_,_=self.import_payload(p,cp,d)
  self.assertEqual(out['kandungan']['kamera_detik'],c['kamera_detik'])
 def setUp(self):
  global BASE
  if BASE is None:
   BASE={p.relative_to(ROOT).as_posix():p.read_bytes() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not str(p.relative_to(ROOT)).startswith('09_REKOD/TRANSAKSI_V16/')}
  for folder in ('05_KEADAAN','09_REKOD','07_ARTIFAK','00_KAWALAN','03_GAYA'):
   shutil.rmtree(ROOT/folder,ignore_errors=True)
  shutil.rmtree(ROOT/TEST,ignore_errors=True)
  for path,data in BASE.items():
   if path.split('/')[0] in ('05_KEADAAN','09_REKOD','07_ARTIFAK','00_KAWALAN','03_GAYA'):
    p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
  self.key=Ed25519PrivateKey.generate();self.n=0
 def trust(self):
  pub=self.key.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw).hex()
  write(KUNCI,{'versi':'1.6.0','kunci':{'UT-KEY':{'aktif':True,'awam_hex':pub,'penyemak':'PENGARANG-UJIAN'}}})
 def sign(self,action,scope,**changes):
  now=datetime.now(timezone.utc);self.n+=1
  p={'versi':1,'id_kelulusan':'UT-'+uuid.uuid4().hex,'id_projek':a.baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')['id_projek'],'tindakan':action,'skop_sha256':a.cincangan_json(scope),'penyemak':'PENGARANG-UJIAN','dikeluarkan_pada':(now-timedelta(seconds=2)).isoformat(),'luput_pada':(now+timedelta(hours=1)).isoformat()};p.update(changes)
  return write(f'{TEST}/approval-{self.n}.yaml',{'muatan':p,'id_kunci':'UT-KEY','tandatangan':self.key.sign(bait(p)).hex()})
 def init(self):
  self.trust();scope=skop_asas('2000-01-01T00:00:00+08:00');mulakan(scope['masa_awal'],self.sign('ASAS_KEADAAN',scope))
 def packet(self,r=None):
  rp=write(f'{TEST}/request.yaml',r or base_request());packet=build(rp)
  self.assertEqual(packet['status'],'SEDIA',packet['konteks_senarai']['penyekat'])
  cp=write(f'{TEST}/context.yaml',packet);return packet,cp
 def rejected(self,fn,code=None):
  with self.assertRaises(Failure) as caught:fn()
  if code:self.assertIn(code,caught.exception.kod)
 def blocked(self,r):
  try:p=build(write(f'{TEST}/request.yaml',r))
  except Failure:return
  self.assertNotEqual(p['status'],'SEDIA')
 def import_payload(self,p,cp,d=None,out=None):
  rp=write(f'{TEST}/response.txt',response(d or payload(p)));return import_respons(rp,cp,out)
 def lock(self,kind='PLOT_RINGKAS',doc='UT-PLOT'):
  data={'id_dokumen':doc,'tajuk':'Ujian neutral','jenis_artifak':kind,'versi':1,'status':'DALAM_SEMAKAN','kuasa_rujukan':'DICADANGKAN','masa_dicipta':a.waktu_utc_semasa(),'gambaran_masukan':{'versi_sumber':[]},'asal_usul':[],'belum_diputuskan_keputusan':[],'ketidakpastian':[],'cadangan_perubahan':[],'laporan_pengesah':{},'kandungan':content(kind)}
  source=write(f'{REVIEW}/{doc}.yaml',data);report=write(f'{REPORT}/{doc}.yaml',semak_artifak(source));scope=skop_kunci(source,report,'PENGARANG-UJIAN')
  result=kunci_artifak(source,report,self.sign('KUNCI_ARTIFAK',scope),'PENGARANG-UJIAN');return a.relatif(result[0])
 def tx(self,idx=1,source='UT-PLOT',target='05_KEADAAN/KEADAAN_WATAK.yaml',field='senarai_watak',after=None):
  before=a.baca_medan_bersarang(a.baca_yaml(target),field)
  change={'id_perubahan':f'UT-C-{idx}','id_peristiwa':f'UT-E-{idx}','laluan_sasaran':target,'laluan_json':field,'sebelum':before,'selepas':after if after is not None else {'C01':{'status':'di perpustakaan','bab':idx}},'sebab':'Peristiwa neutral yang disemak.','artifak_sumber':{'id_dokumen':source,'versi':1}}
  event={'id_peristiwa':change['id_peristiwa'],'status':'DICADANGKAN','mula_pada':(datetime(2000,1,1,tzinfo=timezone(timedelta(hours=8)))+timedelta(days=idx)).isoformat(),'artifak_sumber':change['artifak_sumber'],'perubahan_keadaan':[change]}
  registry=a.baca_yaml(CADANGAN);registry['peristiwa'].append(event);write(CADANGAN,registry)
  return write(f'{TEST}/tx-{idx}.yaml',{'id_urus_niaga':f'UT-TX-{idx}','versi_asas':[{'laluan_fail':target,'sha256':a.cincangan_sha256_fail(target)}],'perubahan_keadaan':[change]})
 def test_F01_prosa_disabled_no_output(self):
  r=base_request('LALUAN-ADEGAN-PROSA');self.rejected(lambda:sediakan(write(f'{TEST}/req.yaml',r),f'{TEST}/out'));self.assertFalse((ROOT/f'{TEST}/out/pakej_konteks.yaml').exists())
 def test_F01_provider_gate(self):
  r=base_request();r['dasar_penyedia']['tugas_dibenarkan']=False;self.blocked(r)
 def test_F02_unknown_route(self):self.blocked(base_request('LALUAN-TIDAK-WUJUD'))
 def test_F02_trigger_mismatch(self):
  r=base_request();r['pencetus']='/plot.ringkas';self.blocked(r)
 def test_F02_unknown_trigger(self):
  r=base_request();r['pencetus']='/tiada';self.blocked(r)
 def test_F03_valid_signature(self):
  self.trust();scope={'uji':1};p=self.sign('UJIAN',scope);self.assertEqual(sahkan_kelulusan(p,'UJIAN',scope)['penyemak'],'PENGARANG-UJIAN')
 def test_F03_forged_signature(self):
  self.trust();p=self.sign('UJIAN',{});d=a.baca_yaml(p);d['tandatangan']='00'*64;write(p,d);self.rejected(lambda:sahkan_kelulusan(p,'UJIAN',{}),'TANDATANGAN')
 def test_F03_wrong_scope(self):
  self.trust();p=self.sign('UJIAN',{});self.rejected(lambda:sahkan_kelulusan(p,'UJIAN',{'x':1}),'SKOP')
 def test_F03_expired_signature(self):
  self.trust();p=self.sign('UJIAN',{},dikeluarkan_pada=(datetime.now(timezone.utc)-timedelta(hours=2)).isoformat(),luput_pada=(datetime.now(timezone.utc)-timedelta(hours=1)).isoformat());self.rejected(lambda:sahkan_kelulusan(p,'UJIAN',{}),'LUPUT')
 def test_F03_wrong_reviewer(self):
  self.trust();p=self.sign('UJIAN',{});self.rejected(lambda:sahkan_kelulusan(p,'UJIAN',{},penyemak='PALSU'),'IDENTITI')
 def test_F03_wrong_project(self):
  self.trust();p=self.sign('UJIAN',{},id_projek='LAIN');self.rejected(lambda:sahkan_kelulusan(p,'UJIAN',{}),'PROJEK')
 def test_F03_replay(self):
  self.trust();p=self.sign('UJIAN',{});proof=sahkan_kelulusan(p,'UJIAN',{})
  write(LEJAR,{'digunakan':{proof['id_kelulusan']: {}}});self.rejected(lambda:sahkan_kelulusan(p,'UJIAN',{}),'DIGUNAKAN')
 def test_F03_lock_valid_and_read(self):
  self.trust();self.lock();self.assertEqual(azam_artifak('UT-PLOT',1)['status'],'DILULUSKAN_DAN_DIKUNCI')
 def test_F03_fake_report_rejected(self):
  self.trust();self.lock();source=f'{REVIEW}/UT-PLOT.yaml';write(f'{REPORT}/UT-PLOT.yaml',{'status':'LULUS'});self.rejected(lambda:skop_kunci(source,f'{REPORT}/UT-PLOT.yaml','PENGARANG-UJIAN'),'LAPORAN_TIDAK_SEPADAN')
 def test_F03_unsigned_legacy_lock(self):
  self.rejected(lambda:azam_artifak('ART-PLOT-RINGKAS-001',2))
 def test_F03_locked_content_tamper(self):
  self.trust();p=self.lock();data=a.baca_yaml(p);data['kandungan']['premis']='Diubah';write(p,data);self.rejected(lambda:azam_artifak('UT-PLOT',1),'CINCANGAN')
 def test_F04_engine_write_rejected(self):
  self.init();self.lock();p=self.tx(target='04_ENJIN/24_ENJIN_KONTRAK_TUGAS.yaml',field='versi',after='9.0');self.rejected(lambda:simulasi(p),'DILINDUNGI')
 def test_F04_allowlist_field_rejected(self):
  self.init();self.lock();p=self.tx(target='05_KEADAAN/JAM_INDUK.yaml',field='zon_waktu',after='UTC');self.rejected(lambda:simulasi(p),'DILINDUNGI')
 def test_F05_locked_import_destination(self):
  p,cp=self.packet();self.rejected(lambda:self.import_payload(p,cp,out='07_ARTIFAK/20_DILULUSKAN_DAN_DIKUNCI/UT.yaml'),'DESTINASI')
 def test_F06_zone_override(self):self.rejected(lambda:azam_rujukan([{'id_dokumen':'UT','versi':1,'dibenarkan_zon':['DRAF']}]),'ZON')
 def test_F06_traversal(self):
  r=base_request();r['rujukan_tambahan']=[{'laluan_fail':'06_BAHAN_RUJUKAN/../../etc/passwd','tajuk_markdown':['x']}];self.blocked(r)
 def test_F07_no_bulk_character_read(self):
  r=base_request();r['pengaktifan_bendera']['watak_diperlukan']=True;self.blocked(r)
 def test_F07_artifact_direct_path(self):
  r=base_request();r['rujukan_tambahan']=[{'laluan_fail':'07_ARTIFAK/20_DILULUSKAN_DAN_DIKUNCI/PLOT_RINGKAS.yaml','yaml_laluan':['kandungan']}];self.blocked(r)
 def test_F08_packet_changed(self):
  p,_=self.packet();p['tugas']['tujuan']='Mengubah cerita';self.rejected(lambda:sahkan_pakej(p),'HASH')
 def test_F08_packet_rehashed(self):
  p,_=self.packet();p['tugas']['tujuan']='Mengubah cerita';p['pakej_sha256']=hash_pakej(p);self.rejected(lambda:sahkan_pakej(p),'PERMINTAAN')
 def test_F08_stale_source(self):
  p,_=self.packet();path='03_GAYA/LARAS_BAHASA.yaml';write(path,(ROOT/path).read_text()+'\n# edit\n');self.rejected(lambda:sahkan_pakej(p),'LAPUK')
 def test_F08_stale_control(self):
  p,_=self.packet();path='00_KAWALAN/PROFIL_BACAAN_TUGAS_V16.yaml';write(path,(ROOT/path).read_text()+'\n# edit\n');self.rejected(lambda:sahkan_pakej(p),'LAPUK')
 def test_F09_mandatory_priority(self):
  r=base_request();r['keutamaan_mengatasi']={'03_GAYA/LARAS_BAHASA.yaml':'P3_PADA_TUNTUTAN'};self.blocked(r)
 def test_F09_mandatory_selector(self):
  r=base_request();r['pemilih_sumber']['03_GAYA/LARAS_BAHASA.yaml']={'yaml_laluan':['id']};self.blocked(r)
 def test_F10_task_budget(self):
  r=base_request();r['tugas']['tujuan']='X'*70000;self.blocked(r)
 def test_F10_final_budget_measured(self):
  p,_=self.packet();self.assertEqual(len(render_arahan(p)),p['konteks_senarai']['ukuran']['arahan_akhir_aksara']);self.assertLessEqual(len(render_arahan(p))+p['simpanan_respons_aksara'],p['had_arahan_aksara'])
 def test_F11_yaml_duplicate(self):self.rejected(lambda:a.hurai_yaml_ketat('a: 1\na: 2\n'))
 def test_F11_yaml_alias(self):self.rejected(lambda:a.hurai_yaml_ketat('a: &x [1]\nb: *x\n'))
 def test_F11_response_root_list(self):
  p,cp=self.packet();rp=write(f'{TEST}/r.txt',MULA+'\n- x\n'+TAMAT);self.rejected(lambda:import_respons(rp,cp),'YAML')
 def test_F11_provider_null(self):
  r=base_request();r['dasar_penyedia']=None;self.blocked(r)
 def test_F11_reference_list_item(self):
  r=base_request();r['artifak_rujukan']=['x'];self.blocked(r)
 def test_F11_incomplete_stream(self):
  p,cp=self.packet();rp=write(f'{TEST}/r.txt',response(payload(p))[:-12]);self.rejected(lambda:import_respons(rp,cp),'PENANDA');self.assertFalse((ROOT/f'{DRAFT}/UT-HASIL__v001.yaml').exists())
 def test_F11_prompt_no_yaml_alias(self):
  p,_=self.packet();text=render_arahan(p);template=text.split(MULA)[1].split(TAMAT)[0];self.assertIsInstance(a.hurai_yaml_ketat(template),dict)
 def test_F12_all_five_output_types(self):
  self.init();self.lock();self.lock('PLOT_TERPERINCI','UT-PLOT-DETAIL');self.lock('KONTRAK_ADEGAN','UT-CONTRACT')
  routes=[('LALUAN-CADANGAN',None,None),('LALUAN-PLOT-RINGKAS',None,None),('LALUAN-PLOT-TERPERINCI','UT-PLOT','sumber_rujukan_plot_ringkas'),('LALUAN-ADEGAN-RANCANGAN','UT-PLOT-DETAIL','sumber_rujukan_plot_terperinci'),('LALUAN-ADEGAN-PROSA','UT-CONTRACT','sumber_rujukan_adegan_kontrak')]
  for route,doc,role in routes:
   r=base_request(route);r['tugas']['id_kontrak_adegan_sumber']='UT-CONTRACT'
   if route=='LALUAN-ADEGAN-PROSA':
    r.pop('konteks_dalam_permintaan',None)
    for wid in ['C01','C02']:
     wp=write('02_KANON/PANDUAN_WATAK/UT-'+wid+'.yaml',{'id_watak':wid,'watak':{'nama_penuh':wid,'kelahiran_tarikh':'1970-01-01','suara_penanda':['Ringkas']}});r['pemilih_sumber'][wp]={'yaml_laluan':['id_watak']}
   if doc:r['artifak_rujukan']=[{'id_dokumen':doc,'versi':1,'peranan':role}]
   p,cp=self.packet(r);d=payload(p);d['artifak']['id_dokumen']='UT-'+p['kontrak_keluaran']['jenis_artifak'];out,_,_=self.import_payload(p,cp,d)
   self.assertEqual(out['jenis_artifak'],p['kontrak_keluaran']['jenis_artifak'])
 def test_F12_wrong_response_type(self):
  p,cp=self.packet();d=payload(p);d['artifak']['jenis_artifak']='PLOT_RINGKAS';self.rejected(lambda:self.import_payload(p,cp,d),'JENIS_ARTIFAK')
 def test_F12_wrong_source_role_kind(self):
  self.trust();self.lock('CADANGAN','UT-CAD');r=base_request('LALUAN-PLOT-TERPERINCI');r['artifak_rujukan']=[{'id_dokumen':'UT-CAD','versi':1,'peranan':'sumber_rujukan_plot_ringkas'}];self.blocked(r)
 def test_F13_unresolved_preserved(self):
  p,cp=self.packet();d=payload(p);d['belum_diputuskan_keputusan']=['Pilihan pintu keluar'];out,_,_=self.import_payload(p,cp,d);self.assertEqual(out['belum_diputuskan_keputusan'],d['belum_diputuskan_keputusan'])
 def test_F14_transaction_success_replay(self):
  self.init();self.lock();p=self.tx();scope=skop_kelulusan(p);approval=self.sign('TRANSAKSI_KEADAAN',scope);laksanakan(p,approval);self.assertEqual(bina_semula()['05_KEADAAN/KEADAAN_WATAK.yaml'],a.baca_yaml('05_KEADAAN/KEADAAN_WATAK.yaml'));self.rejected(lambda:laksanakan(p,approval))
 def test_F14_stale_transaction(self):
  self.init();self.lock();p=self.tx();write('05_KEADAAN/KEADAAN_WATAK.yaml',{'senarai_watak':{'C01':{}}});self.rejected(lambda:simulasi(p),'ASAS')
 def test_F14_event_time_bound_to_approval(self):
  self.init();self.lock();p=self.tx();approval=self.sign('TRANSAKSI_KEADAAN',skop_kelulusan(p));d=a.baca_yaml(CADANGAN);d['peristiwa'][0]['mula_pada']='2000-02-01T00:00:00+08:00';write(CADANGAN,d);self.rejected(lambda:laksanakan(p,approval),'SKOP')
 def test_F14_concurrent_commit_one_wins(self):
  self.init();self.lock();p=self.tx();approval=self.sign('TRANSAKSI_KEADAAN',skop_kelulusan(p))
  script="import sys;sys.path.insert(0,'11_ALAT');from transaksi_v16 import laksanakan;from asas_pelaksanaan import KegagalanPelaksanaan;\ntry:laksanakan(sys.argv[1],sys.argv[2])\nexcept KegagalanPelaksanaan:sys.exit(2)"
  cmds=[subprocess.Popen([sys.executable,'-c',script,p,approval],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE) for _ in range(2)]
  codes=[]
  for child in cmds:child.communicate(timeout=30);codes.append(child.returncode)
  self.assertEqual(sorted(codes),[0,2]);self.assertEqual(len(a.baca_yaml(PERISTIWA)['peristiwa']),1)
 def test_F15_adapter_positive_and_duplicate(self):
  r=write(f'{TEST}/req.yaml',base_request());cp,pr=sediakan(r,f'{TEST}/prepared');p=a.baca_yaml(cp);rp=write(f'{TEST}/response.txt',response(payload(p)));out,_,_=terima_respons(cp,rp);self.assertEqual(out['status'],'DRAF');self.rejected(lambda:terima_respons(cp,rp),'TOLAK_TULIS_GANTI')
 def test_F15_checkpoint_rebind(self):
  p,_=self.packet();upsert_titik_semak(p,'hash','MENUNGGU_RESPONS');p['pakej_sha256']='lain';self.rejected(lambda:upsert_titik_semak(p,'hash','RESPONS_DIIMPORT'),'IDENTITI')
 def test_F15_checkpoint_stale_revision(self):
  p,_=self.packet();upsert_titik_semak(p,'hash','MENUNGGU_RESPONS');self.rejected(lambda:upsert_titik_semak(p,'hash','RESPONS_DIIMPORT',semakan_dijangka=0),'VERSI')
 def test_F15_checkpoint_backwards(self):
  p,_=self.packet();upsert_titik_semak(p,'hash','MENUNGGU_RESPONS');self.rejected(lambda:upsert_titik_semak(p,'hash','MENUNGGU_RESPONS'),'TRANSISI')
 def segments(self):
  p,cp=self.packet();p['tugas']['id_snapshot']='RINTIS';d=payload(p);d['artifak']['id_dokumen']='UT-SEG1';r=base_request();r['segmen']={'indeks':1,'senarai_id_detik':['B01'],'segmen_terakhir':False};p,cp=self.packet(r);d=payload(p);d['artifak']['id_dokumen']='UT-SEG1';first,fp,_=self.import_payload(p,cp,d)
  r['id_pakej']='UT-CTX2';r['segmen_sebelum']={'laluan_fail':a.relatif(fp),'sha256':a.cincangan_sha256_fail(fp)};r['segmen']={'indeks':2,'senarai_id_detik':['B02','B03'],'segmen_terakhir':True};r['tugas']['kapsul_sebelum_sha256']=a.cincangan_json(first['kandungan']['kapsul_sambungan']);p,cp=self.packet(r);d=payload(p);d['artifak']['id_dokumen']='UT-SEG2';_,sp,_=self.import_payload(p,cp,d);return [a.relatif(fp),a.relatif(sp)]
 def test_F16_valid_assembly(self):
  from penyusun_segmen import cantum_segmen
  paths=self.segments();out=cantum_segmen(paths,f'{DRAFT}/UT-JOIN.yaml','UT-JOIN','Ujian');self.assertEqual(a.baca_yaml(out)['kandungan']['laporan_olah']['bilangan_segmen'],2)
 def test_F17_ages_birthday_and_flashback(self):
  from penterjemah_rangka import umur_pada
  self.assertEqual([umur_pada('1978-02-28',d) for d in ['1996-02-27','1996-02-28','1996-03-01','1995-02-28']],[17,18,18,17]);self.assertIsNone(umur_pada('1978-02-28'))
 def test_F17_preserve_pov_time_scene(self):
  from penterjemah_rangka import terjemah
  r={'id_tugas':'UT-TASK','skop':'cadangan','masa':'1999-01-01T12:00:00+08:00','id_adegan':'SC77','pov':'C01','tujuan':'Cadangan neutral'};out,_=terjemah(r)
  for k in ('id_tugas','masa','id_adegan','pov'):self.assertEqual(out['tugas'][k],r[k])
 def test_F17_unknown_outline_field(self):
  from penterjemah_rangka import terjemah
  self.rejected(lambda:terjemah({'masa':'2000-01-01','tidak_dikenali':1}),'RANGKA_MEDAN')
 def test_F18_language_heuristics(self):
  from penyemak_bahasa_melayu import jalankan_melayu_jaminan_mutu
  result=jalankan_melayu_jaminan_mutu(write(f'{TEST}/bahasa.txt','Buku itu di baca dirumah. Dia memperbesarkan ruang itu.'))
  self.assertEqual(result['status'],'GAGAL');self.assertEqual(result['pengesahan_dbp'],'TIDAK_DIDAKWA')
 def test_F19_initial_not_production(self):self.assertFalse(kesediaan()['sedia_kanun'])
 def test_F19_signed_initialisation(self):self.init();self.assertTrue(kesediaan()['sedia_kanun'])
 def test_F19_initial_tamper(self):
  self.init();d=a.baca_yaml('05_KEADAAN/ASAS_KEADAAN.yaml');d['keadaan']['05_KEADAAN/KEADAAN_WATAK.yaml']['senarai_watak']={'C01':{}};write('05_KEADAAN/ASAS_KEADAAN.yaml',d);self.assertFalse(kesediaan()['sedia_kanun'])
 def test_F19_knowledge_pov_time(self):
  path='05_KEADAAN/MATRIKS_PENGETAHUAN.yaml';d=a.baca_yaml(path);d['fakta']={'F1':{'kebenaran':'Pintu timur','knowers':{'C01':{'kepercayaan':'Pintu barat','diperoleh_pada':'2000-01-02T11:00:00+08:00','saluran':'Idris berkata'},'C02':{'kepercayaan':'Pintu timur','diperoleh_pada':'2000-01-02T13:00:00+08:00','saluran':'Melihat'}}}};write(path,d)
  selected={x['laluan_fail']:x['kandungan'] for x in snapshot(base_request()['tugas'],prosa=True)}[path]['fakta']['F1'];self.assertNotIn('kebenaran',selected);self.assertEqual(list(selected['knowers']),['C01'])
 def test_F19_historical_state(self):
  self.init();self.lock();p=self.tx(2);laksanakan(p,self.sign('TRANSAKSI_KEADAAN',skop_kelulusan(p)))
  task=base_request()['tugas'];selected={x['laluan_fail']:x['kandungan'] for x in snapshot(task,prosa=True)};self.assertEqual(selected['05_KEADAAN/KEADAAN_WATAK.yaml']['senarai_watak'],{})
 def test_F19_invalid_knowledge(self):
  self.init();self.lock();p=self.tx(target='05_KEADAAN/MATRIKS_PENGETAHUAN.yaml',field='fakta',after={'F1':{'knowers':{'C01':{'kepercayaan':'x'}}}});self.rejected(lambda:simulasi(p),'PENGETAHUAN')
 def test_F21_sixty_scenes_replay(self):
  self.init();self.lock()
  for n in range(1,61):
   p=self.tx(n);laksanakan(p,self.sign('TRANSAKSI_KEADAAN',skop_kelulusan(p)))
  self.assertEqual(len(a.baca_yaml(PERISTIWA)['peristiwa']),60)
  states=bina_semula()
  for p,d in states.items():self.assertEqual(d,a.baca_yaml(p),p)
  self.assertEqual(states['05_KEADAAN/KEADAAN_WATAK.yaml']['senarai_watak']['C01']['bab'],60)
 def test_F21_event_history_tamper(self):
  self.init();self.lock();p=self.tx();laksanakan(p,self.sign('TRANSAKSI_KEADAAN',skop_kelulusan(p)));d=a.baca_yaml(PERISTIWA);d['peristiwa'][0]['perubahan_keadaan'][0]['selepas']={};write(PERISTIWA,d);self.rejected(bina_semula,'DIUBAH')
 def test_F23_catalog_exact_selection(self):
  from katalog_rujukan import cari,pilih
  results=cari('Pemeriksaan baku minimum',10);self.assertTrue(results);items=[x for x in results if x.get('tajuk_markdown')==['Pemeriksaan baku minimum']];self.assertTrue(items);self.assertEqual(len(pilih([items[0]['id_petikan']])),1)
 def test_F23_unknown_id(self):
  from katalog_rujukan import pilih
  self.rejected(lambda:pilih(['RUJ-TIADA']),'TIDAK_DITEMUI')
 def test_F23_catalog_pipeline(self):
  from katalog_rujukan import cari
  item=next(x for x in cari('Bentuk giliran',20) if x.get('tajuk_markdown')==['Bentuk giliran']);r=base_request();r['pengaktifan_bendera']['dialog_hadir']=False;r['pemilih_sumber'].pop(item['laluan_fail'],None);r['id_rujukan']=[item['id_petikan']];p,_=self.packet(r);self.assertTrue(any(x['laluan_fail']==item['laluan_fail'] and 'Bentuk giliran' in str(x['kandungan']) for x in p['senarai_sumber']))
 def test_F23_dialect_exact(self):
  r=base_request();r['profil_dialek']=['kedah'];p,_=self.packet(r);dialects=[x for x in p['senarai_sumber'] if '/PROFIL_DIALEK/' in x['laluan_fail']];self.assertEqual(len(dialects),1);self.assertTrue(dialects[0]['laluan_fail'].endswith('kedah.yaml'))
 def test_cache_returns_independent_copy(self):
  p='05_KEADAAN/KEADAAN_WATAK.yaml';d=a.baca_yaml(p);d['senarai_watak']['PALSU']={};self.assertNotIn('PALSU',a.baca_yaml(p)['senarai_watak'])
 def test_F18_dialogue_preserved(self):
  from penyemak_bahasa_melayu import jalankan_melayu_jaminan_mutu
  text='“Buku itu di baca dirumah,” katanya.';p=write(f'{TEST}/dialek.txt',text);report=jalankan_melayu_jaminan_mutu(p);self.assertNotEqual(report['status'],'GAGAL');self.assertEqual((ROOT/p).read_text(),text);self.assertTrue(report['wajib_manual_semakan'])
 def test_F16_missing_previous(self):
  r=base_request();r['segmen']['indeks']=2;self.blocked(r)
 def test_lifecycle_resit_protected(self):
  self.rejected(lambda:peralihan('07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/tiada.yaml','serahkan','PENGARANG-UJIAN','','00_KAWALAN/baru.yaml'))

# Kes jenis data ialah serangan bebas, setiap satu muncul dalam laporan.
for field,value in [('urutan_bab',True),('urutan_adegan','1'),('indeks_segmen',0),('segmen_terakhir','false'),('id_bab','LAIN'),('id_adegan','LAIN'),('senarai_id_detik',None),('segmen_prosa',None)]:
 def run(self,field=field,value=value):
  p,cp=self.packet();d=payload(p);d['artifak']['kandungan'][field]=value;self.rejected(lambda:self.import_payload(p,cp,d))
 setattr(Regresi,'test_F11_type_'+field,run)
for key,value in [('id_bab','CH02'),('id_kontrak_adegan_sumber','LAIN'),('segmen_terakhir',True),('senarai_id_detik',['B01'])]:
 def run(self,key=key,value=value):
  from penyusun_segmen import cantum_segmen
  paths=self.segments();target=paths[0] if key=='segmen_terakhir' else paths[1];d=a.baca_yaml(target);d['kandungan'][key]=value;write(target,d);self.rejected(lambda:cantum_segmen(paths,f'{DRAFT}/UT-JOIN.yaml','UT-JOIN','Ujian'))
 setattr(Regresi,'test_F16_reject_'+key,run)
for boundary in range(1,9):
 def run(self,boundary=boundary):
  write(f'{TEST}/a.txt','OLD-A');write(f'{TEST}/b.txt','OLD-B')
  script="""import sys,os
sys.path.insert(0,'11_ALAT')
import storan_berjurnal as s
old=s._raw_write
n=0
def cut(*args,**kwargs):
 global n
 old(*args,**kwargs);n+=1
 if n==int(sys.argv[1]):os._exit(73)
s._raw_write=cut
s.urus_fail({'12_RINTIS/pelaksanaan/UT-V16/a.txt':'NEW-A','12_RINTIS/pelaksanaan/UT-V16/b.txt':'NEW-B'})
"""
  result=subprocess.run([sys.executable,'-c',script,str(boundary)],cwd=ROOT,capture_output=True,timeout=30)
  self.assertIn(result.returncode,(0,73),result.stderr.decode())
  from storan_berjurnal import pulihkan
  pulihkan();pair=tuple((ROOT/f'{TEST}/{x}.txt').read_text() for x in ('a','b'));self.assertIn(pair,[('OLD-A','OLD-B'),('NEW-A','NEW-B')]);pulihkan();self.assertEqual(pair,tuple((ROOT/f'{TEST}/{x}.txt').read_text() for x in ('a','b')))
 setattr(Regresi,'test_F14_crash_boundary_'+str(boundary),run)

class PengawalProp(unittest.TestCase):
 """Prop lokasi mesti sampai ke pakej konteks.

 DISEMBER-LOK-001: seragam_lokasi pernah membaca nama medan lama (prop_sedia)
 dan menulis prop kosong pada semua fail tanpa satu pun ujian gagal.
 """

 def _fail(self):
  return sorted(glob.glob(str(ROOT/'02_KANON/PANDUAN_LOKASI/**/LOK-*.yaml'),recursive=True))

 def test_prop_ada_tidak_kosong(self):
  kosong=[]
  for p in self._fail():
   d=a.baca_yaml(Path(p))
   if not ((d.get('lokasi') or {}).get('prop') or {}).get('ada'):
    kosong.append(Path(p).name)
  self.assertEqual(kosong,[],f'prop.ada kosong: {kosong}')

 def test_pakej_membawa_prop(self):
  import bina_pakej_kanon as bpk
  lid=Path(self._fail()[0]).name[:7]
  data=bpk.lokasi(lid)
  self.assertIsNotNone(data)
  self.assertTrue(data['prop_sedia'],f'prop_sedia kosong dalam pakej untuk {lid}')


class Results(unittest.TextTestResult):
 def __init__(self,*args,**kwargs):super().__init__(*args,**kwargs);self.records=[]
 def addSuccess(self,test):super().addSuccess(test);self.records.append({'id_uji':test._testMethodName,'status':'LULUS'})
 def addFailure(self,test,err):super().addFailure(test,err);self.records.append({'id_uji':test._testMethodName,'status':'GAGAL','butiran':self._exc_info_to_string(err,test)})
 def addError(self,test,err):super().addError(test,err);self.records.append({'id_uji':test._testMethodName,'status':'RALAT','butiran':self._exc_info_to_string(err,test)})

def main():
 if '--inner' not in sys.argv:
  with tempfile.TemporaryDirectory(prefix='novel-v16-test-') as folder:
   target=Path(folder)/'project';shutil.copytree(ROOT,target,ignore=shutil.ignore_patterns('__pycache__','TRANSAKSI_V16'))
   # Ujian sejarah bermula sebelum kelulusan; keadaan produksi dalam lampiran
   # 1.6.2 tidak boleh dijadikan asas ujian mutasi. Pulihkan hanya SALINAN ujian.
   for section in ('05_KEADAAN','09_REKOD'):
    shutil.rmtree(target/section)
   with zipfile.ZipFile(target/'10_UJIAN/fixture_neutral_rc2.zip') as z:
    for entry in z.infolist():
     path=Path(entry.filename)
     if path.is_absolute() or '..' in path.parts or path.parts[0] not in {'05_KEADAAN','09_REKOD'}:
      raise ValueError('Fixture ujian mengandungi laluan tidak sah')
     z.extract(entry,target)
   proc=subprocess.run([sys.executable,str(target/'10_UJIAN/uji_regresi_v16.py'),'--inner'],cwd=target)
   report=target/'09_REKOD/LAPORAN_REGRESI_V16.json'
   if report.exists():shutil.copy2(report,ROOT/'09_REKOD/LAPORAN_REGRESI_V16.json')
   return proc.returncode
 suite=unittest.TestSuite([unittest.defaultTestLoader.loadTestsFromTestCase(Regresi),unittest.defaultTestLoader.loadTestsFromTestCase(PengawalProp)])
 runner=unittest.TextTestRunner(verbosity=2,resultclass=Results);result=runner.run(suite)
 data={'versi':(ROOT/'VERSI').read_text().strip(),'masa':datetime.now(timezone.utc).isoformat(),'status':'LULUS' if result.wasSuccessful() else 'GAGAL','lulus':len([x for x in result.records if x['status']=='LULUS']),'gagal':len(result.failures)+len(result.errors),'ujian':result.records,'mod':'DETERMINISTIK_NEUTRAL_DALAM_SALINAN','ujian_model_langsung':False}
 write('09_REKOD/LAPORAN_REGRESI_V16.json',json.dumps(data,ensure_ascii=False,indent=2));return 0 if result.wasSuccessful() else 1
if __name__=='__main__':raise SystemExit(main())
