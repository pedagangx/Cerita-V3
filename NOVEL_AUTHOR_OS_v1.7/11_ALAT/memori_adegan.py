"""Unjuran terhad mengikut cabang, masa dan pemilik ingatan."""
from datetime import datetime
from asas_pelaksanaan import baca_yaml, KegagalanPelaksanaan

FAIL = '05_KEADAAN/MEMORI_EPISOD.yaml'
HUB = '05_KEADAAN/KEADAAN_HUBUNGAN.yaml'

def masa(nilai):
    try:
        t = datetime.fromisoformat(str(nilai))
        if t.utcoffset() is not None:
            return t
    except ValueError:
        pass
    raise KegagalanPelaksanaan('MASA_PERLU_ZON', str(nilai))

def unjur(kad):
    from memori_naratif import snapshot
    from storan_berjurnal import kunci_projek
    tugas={'masa':kad['pada'],'id_watak':kad['watak'],'pov':kad['pov'],'id_cabang':kad['cabang']}
    with kunci_projek():
        rekod={r['laluan_fail']:r['kandungan'] for r in snapshot(tugas,prosa=True)}
    ingatan=rekod[FAIL]['ingatan']
    perubahan={}
    for e in ingatan:
        perubahan.setdefault(e['tentang'],{}).update(e['perubahan'])
    return {'pov':kad['pov'],'pada':kad['pada'],'hubungan_awal':rekod[HUB]['diad'],'ingatan':ingatan,'keadaan_diketahui':perubahan,'pengetahuan_pov':rekod['05_KEADAAN/MATRIKS_PENGETAHUAN.yaml']['fakta']}

def sahkan_peristiwa(senarai):
    dilihat=set()
    turutan=set()
    if not isinstance(senarai,list):
        raise KegagalanPelaksanaan('MEMORI_TIDAK_SAH','peristiwa mesti senarai')
    for e in senarai:
        medan=('id','pada','cabang','pemilik','tentang','ingatan','sumber','urutan','perubahan')
        if not isinstance(e,dict) or any(k not in e for k in medan) or any(not isinstance(e[k],str) or not e[k].strip() for k in medan[:7]) or type(e['urutan'])!=int or not isinstance(e['perubahan'],dict):
            raise KegagalanPelaksanaan('MEMORI_TIDAK_SAH','medan wajib atau jenis nilai')
        key=(e['cabang'],e['pemilik'],masa(e['pada']),e['urutan'])
        if e['id'] in dilihat or key in turutan:
            raise KegagalanPelaksanaan('MEMORI_PENDUA',e['id'])
        dilihat.add(e['id'])
        turutan.add(key)
