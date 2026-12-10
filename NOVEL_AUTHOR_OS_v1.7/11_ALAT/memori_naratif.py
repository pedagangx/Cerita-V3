"""Gambaran adegan dan kesediaan; keputusan tidak disimpulkan daripada chat."""
from copy import deepcopy
from datetime import datetime
from zoneinfo import ZoneInfo
from asas_pelaksanaan import baca_yaml, cincangan_json, cincangan_sha256_fail, KegagalanPelaksanaan
from kontrak_v16 import wajib

ASAS='05_KEADAAN/ASAS_KEADAAN.yaml'
STATE=['05_KEADAAN/JAM_INDUK.yaml','05_KEADAAN/MATRIKS_PENGETAHUAN.yaml',
       '05_KEADAAN/KEADAAN_SUARA_WATAK.yaml','05_KEADAAN/KEADAAN_WATAK.yaml',
       '05_KEADAAN/KEADAAN_HUBUNGAN.yaml','05_KEADAAN/KEADAAN_JALINAN_DAN_JANJI_CERITA.yaml',
       '05_KEADAAN/LEJAR_KEPUTUSAN_EDITORIAL.yaml','05_KEADAAN/MEMORI_EPISOD.yaml']

def masa_iso(teks):
    wajib(type(teks) is str, 'MASA_CERITA_WAJIB', teks)
    try: dt=datetime.fromisoformat(teks)
    except ValueError as e:raise KegagalanPelaksanaan('MASA_CERITA_TIDAK_SAH', teks) from e
    return dt if dt.tzinfo else dt.replace(tzinfo=ZoneInfo('Asia/Kuala_Lumpur'))

def kesediaan():
    from autoriti_kelulusan import LEJAR,KUNCI
    missing=[];initial=baca_yaml(ASAS);clock=baca_yaml(STATE[0]);project=baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')
    entry=baca_yaml(LEJAR)['digunakan'].get(initial.get('id_kelulusan'),{})
    if initial.get('status')!='DILULUSKAN' or entry.get('asas_sha256')!=cincangan_json(initial):missing.append('ASAS_KEADAAN_BELUM_DISAHKAN')
    else:
        try:sahkan_asas(initial)
        except KegagalanPelaksanaan as e:missing.append(e.kod)
    try:masa_iso(clock['kanonik_datetime'])
    except (KegagalanPelaksanaan,KeyError):missing.append('JAM_INDUK_BELUM_DITETAPKAN')
    if not any(k.get('aktif') is True for k in baca_yaml(KUNCI)['kunci'].values()):missing.append('KUNCI_PENGARANG_BELUM_DIKONFIGURASI')
    if project.get('benarkan_pemuktamadan_kanon') is not True:missing.append('PEMUKTAMADAN_KANON_DIMATIKAN')
    return {'status':'SEDIA_KANUN' if not missing else 'SEDIA_DRAF','sedia_draf':True,'sedia_kanun':not missing,'kekurangan':missing}

def snapshot(tugas, *, prosa=False):
    ids=tugas.get('id_watak',[])
    wajib(type(ids) is list and all(type(i) is str for i in ids), 'ID_WATAK_TIDAK_SAH', ids)
    pov=tugas.get('pov') or tugas.get('sudut_pandangan_watak')
    moment=masa_iso(tugas.get('masa'))
    if prosa: wajib(pov in ids and bool(ids), 'POV_WAJIB_DALAM_WATAK', pov)
    initial=baca_yaml(ASAS)
    historical=bina_semula(moment) if initial.get('status')=='DILULUSKAN' else None
    records=[]
    for path in STATE:
        data=historical.get(path,{'peristiwa':[]}) if historical is not None else baca_yaml(path)
        if path.endswith('JAM_INDUK.yaml'):
            chosen={'masa_adegan':moment.isoformat(),'zon_waktu':data['zon_waktu'],'kanonik_datetime':data['kanonik_datetime']}
        elif path.endswith('MATRIKS_PENGETAHUAN.yaml'):
            facts={}
            for fid,fact in data['fakta'].items():
                known={}
                for who,info in fact.get('knowers',{}).items():
                    if who not in ([pov] if prosa else ids):continue
                    if not isinstance(info,dict) or not info.get('saluran'):continue
                    acquired=info.get('diperoleh_pada')
                    if acquired and masa_iso(acquired)<=moment:known[who]=deepcopy(info)
                if known:
                    # Penulis POV menerima kepercayaan watak; kebenaran dunia tidak diselitkan.
                    facts[fid]={'knowers':known} if prosa else {**deepcopy(fact),'knowers':known}
            chosen={'fakta':facts,'had_akses_pov':pov if prosa else None}
        elif 'SUARA_WATAK' in path or path.endswith('KEADAAN_WATAK.yaml'):
            chosen={'senarai_watak':{k:v for k,v in data['senarai_watak'].items() if k in ids}}
        elif path.endswith('MEMORI_EPISOD.yaml'):
            branch=tugas.get('id_cabang','UTAMA').casefold()
            chosen={'ingatan':[deepcopy(e) for e in sorted(data['peristiwa'],key=lambda e:(masa_iso(e['pada']),e['urutan'])) if e['pemilik']==pov and e['tentang'] in ids and e['cabang'].casefold()==branch and masa_iso(e['pada'])<=moment]}
        elif path.endswith('KEADAAN_HUBUNGAN.yaml'):
            chosen={'diad':{k:v for k,v in data['diad'].items() if set(v.get('pihak',v.get('id_watak',k.split('|')))) <= set(ids) and len(v.get('pihak',v.get('id_watak',k.split('|')))) == 2}}
            if prosa:
                for key,diad in list(chosen['diad'].items()):
                    chosen['diad'][key]={k:v for k,v in diad.items() if k not in {'arah','peribadi'}}
                    chosen['diad'][key]['arah']={k:v for k,v in diad.get('arah',{}).items() if k.startswith(pov+'->')}
        elif path.endswith('LEJAR_KEPUTUSAN_EDITORIAL.yaml'):
            chosen={'keputusan':[x for x in data['keputusan'] if x.get('status')!='DIGANTI' and
                (not x.get('id_adegan') or x['id_adegan']==tugas.get('id_adegan')) and
                (not x.get('id_bab') or x['id_bab']==tugas.get('id_bab'))]}
        else:
            chosen={k:v for k,v in data.items() if k in ('jalinan','janji','status_jalinan')}
        records.append({'laluan_fail':path,'kandungan':chosen,'sha256':cincangan_sha256_fail(path)})
    return records

def sahkan_asas(initial):
    from autoriti_kelulusan import sahkan_kelulusan,LEJAR
    wajib(initial.get('status')=='DILULUSKAN','ASAS_KEADAAN_BELUM_DISAHKAN',ASAS)
    proof=initial.get('kelulusan_bertandatangan');scope=initial.get('skop')
    wajib(type(proof) is dict and type(scope) is dict,'BUKTI_ASAS_TIADA','')
    p=sahkan_kelulusan(proof,'ASAS_KEADAAN',scope,semak_guna=False,sah_pada=initial['masa_disahkan'])
    wajib(initial['keadaan']==scope['keadaan'] and initial['id_kelulusan']==p['id_kelulusan'],'ASAS_TELAH_DIUBAH','')
    ledger=baca_yaml(LEJAR)['digunakan'].get(p['id_kelulusan'],{})
    wajib(ledger.get('asas_sha256')==cincangan_json(initial),'BUKTI_ASAS_LEJAR_TIDAK_SEPADAN','')
    return scope

def sahkan_keadaan(path,data):
    if path.endswith('MEMORI_EPISOD.yaml'):
        from memori_adegan import sahkan_peristiwa
        sahkan_peristiwa(data.get('peristiwa'))
    if path.endswith('JAM_INDUK.yaml'):masa_iso(data['kanonik_datetime'])
    if path.endswith('MATRIKS_PENGETAHUAN.yaml'):
        wajib(type(data.get('fakta')) is dict,'MATRIKS_FAKTA_TIDAK_SAH','')
        for fid,fact in data['fakta'].items():
            wajib(type(fact) is dict and type(fact.get('knowers')) is dict,'MATRIKS_PENGETAHUAN_TIDAK_SAH',fid)
            for who,info in fact['knowers'].items():
                wajib(type(info) is dict and type(info.get('saluran')) is str and bool(info['saluran']) and 'kepercayaan' in info,'SUMBER_PENGETAHUAN_WAJIB',who)
                masa_iso(info.get('diperoleh_pada'))

def bina_semula(pada=None):
    initial=baca_yaml(ASAS)
    scope0=sahkan_asas(initial)
    if pada:wajib(pada>=masa_iso(scope0['masa_awal']),'SEJARAH_SEBELUM_ASAS_TIADA','Sediakan asas lebih awal melalui migrasi yang disemak')
    states=deepcopy(initial['keadaan']);seen=set()
    last=masa_iso(scope0['masa_awal'])
    from autoriti_kelulusan import sahkan_kelulusan,LEJAR
    ledger=baca_yaml(LEJAR)['digunakan']
    from asas_pelaksanaan import baca_medan_bersarang,tetapkan_medan_bersarang
    for event in baca_yaml('05_KEADAAN/LEJAR_PERISTIWA.yaml')['peristiwa']:
        wajib(event['id_peristiwa'] not in seen,'PERISTIWA_PENDUA',event['id_peristiwa']);seen.add(event['id_peristiwa'])
        moment=masa_iso(event['mula_pada']);wajib(moment>=last,'PERISTIWA_MASA_MUNDUR',event['id_peristiwa']);last=moment
        scope=event.get('skop_kelulusan',{})
        proof=sahkan_kelulusan(event.get('kelulusan_bertandatangan',{}),'TRANSAKSI_KEADAAN',scope,semak_guna=False,sah_pada=event.get('dimuktamadkan_pada'))
        wajib(event['id_kelulusan']==proof['id_kelulusan'] and ledger.get(proof['id_kelulusan'],{}).get('id_urus_niaga')==event['id_urus_niaga'],'BUKTI_PERISTIWA_TIDAK_SEPADAN',event['id_peristiwa'])
        original={k:v for k,v in event.items() if k not in ('id_kelulusan','id_urus_niaga','dimuktamadkan_pada','skop_kelulusan','kelulusan_bertandatangan')};original['status']='DICADANGKAN'
        wajib(original in scope.get('sumber_peristiwa',[]),'PERISTIWA_TELAH_DIUBAH',event['id_peristiwa'])
        if pada and moment>pada:continue
        for change in event.get('perubahan_keadaan',[]):
            p=change['laluan_sasaran'];current=states.get(p)
            wajib(current is not None,'ASAS_SASARAN_TIADA',p)
            wajib(baca_medan_bersarang(current,change['laluan_json'])==change['sebelum'],'SEJARAH_TIDAK_SEPADAN',p)
            tetapkan_medan_bersarang(current,change['laluan_json'],change['selepas'])
    return states
