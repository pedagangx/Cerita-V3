#!/usr/bin/env python3
"""Jalankan struktur warisan, regresi v1.6 dan semakan keluaran; ringkaskan bukti."""
import json,shutil,subprocess,sys,tempfile
from pathlib import Path
from datetime import datetime,timezone
import yaml
ROOT=Path(__file__).resolve().parents[1]
def main():
 codes=[]
 with tempfile.TemporaryDirectory(prefix='novel-struktur-') as folder:
  target=Path(folder)/'project';shutil.copytree(ROOT,target,ignore=shutil.ignore_patterns('__pycache__','TRANSAKSI_V16'))
  codes.append(subprocess.call([sys.executable,str(target/'10_UJIAN/uji_struktur_warisan.py')],cwd=target))
  report=target/'09_REKOD/LAPORAN_STRUKTUR_WARISAN.yaml'
  if report.exists():shutil.copy2(report,ROOT/'09_REKOD/LAPORAN_STRUKTUR_WARISAN.yaml')
 for script in ['10_UJIAN/jalankan_guard.py','10_UJIAN/uji_regresi_v16.py','10_UJIAN/semak_keluaran_v16.py']:
  codes.append(subprocess.call([sys.executable,str(ROOT/script)],cwd=ROOT))
 groups=[]
 for name in ['LAPORAN_STRUKTUR_WARISAN.yaml','LAPORAN_GUARD.yaml','LAPORAN_REGRESI_V16.json','LAPORAN_KELUARAN_V16.json']:
  p=ROOT/'09_REKOD'/name
  if p.exists():
   d=yaml.safe_load(p.read_text());groups.append({'fail':name,'status':d['status'],'lulus':d.get('lulus',0),'gagal':d.get('gagal',0)})
 ok=not any(codes) and len(groups)==4
 report={'id_laporan':'UJI-V16-GABUNGAN','versi':(ROOT/'VERSI').read_text().strip(),'masa':datetime.now(timezone.utc).isoformat(),'status':'LULUS' if ok else 'GAGAL','lulus':sum(x['lulus'] for x in groups),'gagal':sum(x['gagal'] for x in groups),'kumpulan':groups,'ujian_model_langsung':'BELUM_DIJALANKAN','batas':'Struktur, kelakuan kod dan fixtures neutral; bukan jaminan mutu novel atau keselamatan pemasangan OS.'}
 (ROOT/'09_REKOD/LAPORAN_UJIAN.yaml').write_text(yaml.safe_dump(report,allow_unicode=True,sort_keys=False));print(yaml.safe_dump(report,allow_unicode=True,sort_keys=False));return 0 if ok else 1
if __name__=='__main__':raise SystemExit(main())
