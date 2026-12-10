"""Semakan keluaran: sintaks, pautan tempatan, versi, tarikh dan gold set rujukan."""
import ast,json,re,sys
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'11_ALAT'))
from asas_pelaksanaan import baca_yaml,hurai_yaml_ketat
from katalog_rujukan import cari,pilih

def main():
 rows=[]
 def record(name,ok,detail):rows.append({'id_uji':name,'status':'LULUS' if ok else 'GAGAL','butiran':detail})
 errors=[]
 for p in ROOT.rglob('*.py'):
  try:ast.parse(p.read_text(encoding='utf-8'))
  except Exception as e:errors.append(str(p.relative_to(ROOT))+': '+str(e))
 record('F22_sintaks_python',not errors,errors)
 broken=[];count=0
 for p in ROOT.rglob('*.md'):
  for m in re.finditer(r'\[[^\]\n]+\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
   link=m[1].split('#')[0]
   if not link or re.match(r'^[a-zA-Z]+:',link):continue
   count+=1
   if not (p.parent/link).exists():broken.append({'fail':str(p.relative_to(ROOT)),'sasaran':link})
 record('F22_pautan_tempatan',not broken,{'diperiksa':count,'rosak':broken})
 version=(ROOT/'VERSI').read_text().strip()
 record('F22_versi_aktif',version=='1.7.0' and all(baca_yaml('00_KAWALAN/'+name)['versi']==version for name in ['DAFTAR_LALUAN.yaml','INDEKS_PENCETUS.yaml','PROFIL_BACAAN_TUGAS_V16.yaml']),version)
 record('F20_nota_tarikh', '29 September 1977' not in (ROOT/'BACA_DAHULU.md').read_text() and 'Mei 1997' not in baca_yaml('05_KEADAAN/KEADAAN_SKOR_TABU.yaml')['status'],'Dua nota bercanggah diselaraskan; bukan audit semantik seluruh novel.')
 yaml_errors=[];excluded=[]
 historical={'09_REKOD/URUS_NIAGA/TX_KELULUSAN_2026-09-29_SPESIFIKASI.yaml','09_REKOD/URUS_NIAGA/TX_TETAPAN_SEMULA_2026-09-30_SPESIFIKASI.yaml'}
 for p in ROOT.rglob('*.yaml'):
  rel=p.relative_to(ROOT).as_posix()
  if '/TRANSAKSI_V16/' in rel:continue
  try:hurai_yaml_ketat(p.read_text())
  except Exception as e:
   if rel in historical:excluded.append(rel)
   else:yaml_errors.append({'fail':rel,'sebab':str(e)})
 record('F11_yaml_ketat',not yaml_errors,{'ralat':yaml_errors,'spesifikasi_sejarah_tidak_boleh_dilaksanakan':excluded})
 gold=baca_yaml('10_UJIAN/GOLD_SET_RUJUKAN_V16.yaml')['kes'];hits=[]
 for case in gold:
  candidates=cari(case['kueri'],5);found=case['id_dijangka'] in [c['id_petikan'] for c in candidates];hits.append(found)
  record('F23_'+case['id_kes'],found,{'kueri':case['kueri'],'hit_at_5':found})
 entries=baca_yaml('00_KAWALAN/KATALOG_RUJUKAN_V16.yaml')['petikan'];bad=[]
 for e in entries:
  if not {'sumber_asal','sha256','status_pengesahan','hak_penggunaan'}<=set(e):bad.append(e['id_petikan'])
 record('F23_provenans_katalog',not bad and len({e['id_petikan'] for e in entries})==len(entries),{'petikan':len(entries),'ralat':bad,'pengesahan_fakta':'BELUM_DILAKSANAKAN'})
 data={'versi':version,'masa':datetime.now(timezone.utc).isoformat(),'status':'LULUS' if all(x['status']=='LULUS' for x in rows) else 'GAGAL','lulus':sum(x['status']=='LULUS' for x in rows),'gagal':sum(x['status']=='GAGAL' for x in rows),'ujian':rows,'carian_gold_set':{'hit_at_5':sum(hits)/len(hits),'bilangan':len(hits),'skop':'Kueri tajuk/bahasa yang dipilih; bukan ketepatan semantik semua rujukan.'}}
 (ROOT/'09_REKOD/LAPORAN_KELUARAN_V16.json').write_text(json.dumps(data,ensure_ascii=False,indent=2));print(json.dumps(data,ensure_ascii=False,indent=2));return 0 if data['status']=='LULUS' else 1
if __name__=='__main__':raise SystemExit(main())
