"""Kontrak jenis, integriti dan destinasi yang dikongsi setiap pintu masuk."""
from copy import deepcopy
from asas_pelaksanaan import (KegagalanPelaksanaan, baca_yaml, laluan_selamat, relatif,
    cincangan_sha256_fail, cincangan_sha256_teks, yaml_tekal)

JENIS_LALUAN = {
    'LALUAN-KEINTIMAN-ADEGAN':'RANCANGAN_ADEGAN_INTIM',
    'LALUAN-CADANGAN': 'CADANGAN',
    'LALUAN-PLOT-RINGKAS': 'PLOT_RINGKAS',
    'LALUAN-PLOT-TERPERINCI': 'PLOT_TERPERINCI',
    'LALUAN-ADEGAN-RANCANGAN': 'KONTRAK_ADEGAN',
    'LALUAN-ADEGAN-PROSA': 'SEGMEN_PROSA',
    'LALUAN-RINTIS-PERCUBAAN': 'SEGMEN_PROSA',
}

def wajib(ok, kod, mesej):
    if not ok: raise KegagalanPelaksanaan(kod, str(mesej))

def jenis_laluan(route, requested=None):
    expected = JENIS_LALUAN.get(route)
    wajib(expected is not None, 'LALUAN_KELUARAN_BELUM_DISOKONG', route)
    wajib(requested in (None, expected), 'JENIS_LALUAN_TIDAK_SEPADAN', f'{requested} / {expected}')
    return expected

def destinasi_draf(path):
    target = laluan_selamat(path)
    root = laluan_selamat('07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN')
    wajib(target.parent == root and target.suffix == '.yaml', 'DESTINASI_DRAF_TIDAK_SAH', relatif(target))
    return target

def hash_pakej(pakej):
    data = deepcopy(pakej)
    data.pop('masa_dicipta', None); data.pop('pakej_sha256', None)
    return cincangan_sha256_teks(yaml_tekal(data))

def sahkan_pakej(pakej, *, segar=True):
    wajib(isinstance(pakej, dict), 'PAKEJ_SKEMA_TIDAK_SAH', 'Objek diperlukan')
    wajib(pakej.get('status') == 'SEDIA', 'KONTEKS_PAKEJ_TIDAK_SEDIA', pakej.get('status'))
    wajib(pakej.get('pakej_sha256') == hash_pakej(pakej), 'PAKEJ_HASH_TIDAK_SEPADAN', pakej.get('id_pakej'))
    jenis_laluan(pakej.get('id_laluan'), pakej.get('kontrak_keluaran', {}).get('jenis_artifak'))
    sources = pakej.get('senarai_sumber', [])
    loaded = {s['laluan_fail'] for s in sources}
    required = set(pakej['konteks_senarai']['wajib_senarai_sumber'])
    wajib(required <= loaded, 'SUMBER_WAJIB_TIADA', sorted(required - loaded))
    if segar:
        for s in sources:
            if s['laluan_fail'] == 'KONTEKS_DALAM_PERMINTAAN': continue
            wajib(cincangan_sha256_fail(s['laluan_fail']) == s['sha256'], 'SUMBER_KONTEKS_LAPUK', s['laluan_fail'])
        for s in pakej.get('kebergantungan_pelaksanaan', []):
            wajib(cincangan_sha256_fail(s['laluan_fail']) == s['sha256'], 'KAWALAN_KONTEKS_LAPUK', s['laluan_fail'])
        req = pakej.get('permintaan_sumber', {})
        wajib(req.get('laluan_fail') and req.get('sha256'), 'ASAL_PERMINTAAN_TIADA', 'Bina semula pakej v1.6')
        wajib(cincangan_sha256_fail(req['laluan_fail']) == req['sha256'], 'PERMINTAAN_LAPUK', req['laluan_fail'])
        from penyemak_syarat_pelaksanaan import sahkan_syarat
        report = sahkan_syarat(pakej['id_laluan'], req['laluan_fail'])
        wajib(report['status'] == 'LULUS', 'SYARAT_PELAKSANAAN_GAGAL', report['hasil'])
        from pembina_pakej_konteks import bina_konteks_pakej
        expected=bina_konteks_pakej(req['laluan_fail'],pakej['profil_model'])
        wajib(expected['pakej_sha256']==pakej['pakej_sha256'],'PAKEJ_TIDAK_SEPADAN_DENGAN_PERMINTAAN','Bina semula konteks; jangan sunting pakej terbitan')
    return pakej

def objek(value, name):
    wajib(type(value) is dict, 'RESPONS_JENIS_TIDAK_SAH', name + ' mesti objek')
    return value

def senarai(value, name):
    wajib(type(value) is list, 'RESPONS_JENIS_TIDAK_SAH', name + ' mesti senarai')
    return value

def teks(value, name):
    wajib(type(value) is str and bool(value.strip()), 'RESPONS_JENIS_TIDAK_SAH', name + ' mesti teks tidak kosong')
    return value

def medan_dikenali(value, fields, name):
    wajib(not (set(value) - set(fields)), 'RESPONS_MEDAN_TIDAK_DIKENALI', f'{name}: {sorted(set(value)-set(fields))}')

def skema_jenis(jenis):
    return baca_yaml('00_KAWALAN/KONTRAK_KELUARAN_V16.yaml')['jenis'][jenis]

def sahkan_kandungan(kandungan, jenis, tugas, segmen):
    objek(kandungan, 'artifak.kandungan')
    schema = skema_jenis(jenis)
    fields = schema['medan']
    medan_dikenali(kandungan, fields, 'kandungan')
    for name, typ in fields.items():
        wajib(name in kandungan, 'RESPONS_MEDAN_WAJIB', name)
        value = kandungan[name]
        if typ == 'teks': teks(value, name)
        elif typ == 'senarai': senarai(value, name)
        elif typ == 'objek': objek(value, name)
        elif typ == 'positif': wajib(type(value) is int and value > 0, 'RESPONS_JULAT_TIDAK_SAH', name)
        elif typ == 'boolean': wajib(type(value) is bool, 'RESPONS_JENIS_TIDAK_SAH', name)
    for name in ('id_bab', 'id_adegan', 'urutan_bab', 'urutan_adegan', 'id_kontrak_adegan_sumber','id_sumber_rujukan_ringkas_plot'):
        if name in fields and tugas.get(name) is not None:
            wajib(kandungan[name] == tugas[name], 'RESPONS_IDENTITI_TIDAK_SEPADAN', name)
    if jenis == 'SEGMEN_PROSA':
        for key, target in [('indeks_segmen','indeks'), ('senarai_id_detik','senarai_id_detik'), ('segmen_terakhir','segmen_terakhir')]:
            wajib(kandungan[key] == segmen[target], 'RESPONS_SEGMEN_TIDAK_SEPADAN', key)
        beats = kandungan['senarai_id_detik']
        wajib(all(type(x) is str and x for x in beats) and len(beats)==len(set(beats)), 'DETIK_TIDAK_SAH', beats)
    if jenis == 'KONTRAK_ADEGAN':
        beats = kandungan['detik_peta']; ids = []
        for beat in beats:
            objek(beat, 'detik'); teks(beat.get('id_detik'), 'id_detik'); ids.append(beat['id_detik'])
        wajib(bool(ids) and len(ids)==len(set(ids)), 'DETIK_TIDAK_SAH', ids)
    if jenis=='RANCANGAN_ADEGAN_INTIM':
        from kraf_rc2 import semak_kad
        semak_kad(kandungan,set(tugas.get('id_watak',[])))
    return kandungan
