"""Indeks tajuk/medan; memulangkan petikan terpilih, bukan kandungan perpustakaan penuh."""
from collections import Counter
from pathlib import Path
import re
from asas_pelaksanaan import AKAR,baca_yaml,cincangan_sha256_teks,cincangan_sha256_fail,relatif
from kontrak_v16 import wajib
KATALOG='00_KAWALAN/KATALOG_RUJUKAN_V16.yaml'

def bina_katalog():
 entries=[]
 for path in sorted((AKAR/'06_BAHAN_RUJUKAN').rglob('*')):
  if not path.is_file() or path.suffix not in ('.md','.yaml'):continue
  rel=relatif(path);digest=cincangan_sha256_fail(path)
  if path.suffix=='.md':
   titles=re.findall(r'^#{1,6}\s+(.+?)\s*$',path.read_text(encoding='utf-8'),flags=re.M)
   counts=Counter(t.casefold() for t in titles)
   for title in titles:
    if counts[title.casefold()]!=1:continue
    entries.append({'id_petikan':'RUJ-'+cincangan_sha256_teks(rel+'#'+title)[:16].upper(),'laluan_fail':rel,'tajuk_markdown':[title],
     'sha256':digest,'topik':[path.parent.name,path.stem],'sumber_asal':'FAIL_PROJEK:'+rel,'status_pengesahan':'BELUM_DISAHKAN_SECARA_BEBAS','hak_penggunaan':'IKUT_SUMBER_ASAL'})
  else:
   data=baca_yaml(path)
   if not isinstance(data,dict):continue
   for key in data:
    if not isinstance(key,str):continue
    entries.append({'id_petikan':'RUJ-'+cincangan_sha256_teks(rel+'::'+key)[:16].upper(),'laluan_fail':rel,'yaml_laluan':[key],
     'sha256':digest,'topik':[path.parent.name,path.stem],'sumber_asal':'FAIL_PROJEK:'+rel,'status_pengesahan':'BELUM_DISAHKAN_SECARA_BEBAS','hak_penggunaan':'IKUT_SUMBER_ASAL'})
 return {'versi':'1.6.0','kaedah':'Tajuk Markdown unik dan medan YAML akar. Tajuk pendua tidak dipilih secara kabur. Tiada dakwaan pengesahan fakta atau lesen baharu.','petikan':entries}

def cari(query,had=10):
 words=set(re.findall(r'\w+',query.casefold()))
 candidates=[]
 for item in baca_yaml(KATALOG)['petikan']:
  bag=set(re.findall(r'\w+',str(item['topik']+item.get('tajuk_markdown',[])+item.get('yaml_laluan',[])).casefold()))
  score=len(words & bag)
  if score:candidates.append((score,item))
 candidates.sort(key=lambda pair:(-pair[0],pair[1]['id_petikan']))
 return [{'skor_padanan_kata':s,**entry} for s,entry in candidates[:had]]

def pilih(ids):
 wajib(type(ids) is list and len(ids)<=12 and all(type(x) is str for x in ids),'ID_RUJUKAN_TIDAK_SAH','Maksimum 12 petikan setiap permintaan')
 registry={x['id_petikan']:x for x in baca_yaml(KATALOG)['petikan']};result=[]
 for key in ids:
  wajib(key in registry,'ID_RUJUKAN_TIDAK_DITEMUI',key);entry=registry[key]
  wajib(cincangan_sha256_fail(entry['laluan_fail'])==entry['sha256'],'INDEKS_RUJUKAN_LAPUK',key)
  result.append({k:v for k,v in entry.items() if k in ('laluan_fail','tajuk_markdown','yaml_laluan')})
 return result
