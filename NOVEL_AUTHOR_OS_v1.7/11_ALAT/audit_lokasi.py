"""Audit menyeluruh kanun lokasi terhadap dosier, peta penempatan dan skema."""
import glob
import os
import re
import sys
from collections import defaultdict

import yaml

E = r'C:\Users\User\Documents\NovelAuthorOS\projek\NOVEL_AUTHOR_OS_v1.7'
LOK = os.path.join(E, '02_KANON', 'PANDUAN_LOKASI')
WAT = os.path.join(E, '02_KANON', 'PANDUAN_WATAK')

laporan = defaultdict(list)


def baca(p):
    return yaml.safe_load(open(p, encoding='utf-8'))


# ---- indeks dosier ----
dosier = {}
nama_ke_id = {}
for f in glob.glob(os.path.join(WAT, '*.yaml')):
    d = baca(f)
    wid = d.get('id_watak')
    dosier[wid] = d
    w = d.get('watak') or {}
    for n in [w.get('nama_penuh'), w.get('nama_panggilan')]:
        if n:
            nama_ke_id[re.sub(r'[^a-z]', '', str(n).lower())] = wid


def _kunci(n: str) -> str:
    return re.sub(r'[^a-z]', '', str(n).lower())


def id_daripada_tag(tag):
    t = _kunci(tag.lstrip('#'))
    if t in nama_ke_id:
        return nama_ke_id[t]
    for n, wid in nama_ke_id.items():
        if _kunci(n) == t:
            return wid
    # padan bahagian nama (Amirah untuk Nur Amirah binti Razali)
    for n, wid in nama_ke_id.items():
        if t and t in _kunci(n):
            return wid
    # buang gelaran
    for gelar in ('dato', 'datin', 'dr', 'ustaz', 'ustazah', 'haji', 'kak', 'pak', 'mak'):
        if t.startswith(gelar):
            sisa = t[len(gelar):]
            if sisa in nama_ke_id:
                return nama_ke_id[sisa]
            for n, wid in nama_ke_id.items():
                if sisa and sisa in _kunci(n):
                    return wid
    return None


# ---- peta penempatan ----
peta = baca(os.path.join(E, '02_KANON', 'PETA_PENEMPATAN_FELDA.yaml'))
lot_peta = {}
for lot_id, lot in (peta.get('rumah_bernama') or {}).items():
    lot_peta[lot_id] = {'blok': lot.get('blok'), 'varian': lot.get('varian_rumah'),
                        'pemilik': lot.get('nama'), 'lokasi': lot.get('id_lokasi')}

fail = sorted(glob.glob(os.path.join(LOK, '**', 'LOK-*.yaml'), recursive=True))
id_wujud = {baca(p).get('id_lokasi') for p in fail}
ARKIB = os.path.join(E, '02_KANON', '_ARKIB')
id_terlihat = defaultdict(list)
pencetus = defaultdict(list)

for p in fail:
    d = baca(p)
    lk = d.get('lokasi') or {}
    nama_fail = os.path.basename(p)
    lid = d.get('id_lokasi')
    id_terlihat[lid].append(nama_fail)

    # 1. ID sepadan nama fail
    if not nama_fail.startswith(str(lid) + '_'):
        laporan['ID_TIDAK_SEPADAN'].append(f'{nama_fail}: id {lid}')

    # 2. Zon sepadan folder
    folder = os.path.basename(os.path.dirname(p)).lower()
    if lk.get('zon') and lk['zon'].lower() != folder:
        laporan['ZON_TIDAK_SEPADAN_FOLDER'].append(f'{nama_fail}: zon {lk["zon"]} vs folder {folder}')

    # 3. Pencetus
    for t in [lk.get('pencetus')] + list(lk.get('nama_lain') or []):
        if t:
            pencetus[t].append(lid)

    # 4. Status vs kelengkapan skema
    wajib = ['pencetus', 'nama_lokasi', 'jenis', 'zon', 'privasi', 'penerangan_fizikal',
             'pelan_lantai', 'prop', 'objek_seks', 'ciri_sensori', 'akses',
             'pintu_keluar', 'garis_pandang', 'risiko_intim', 'fungsi_naratif']
    hilang = [k for k in wajib if not lk.get(k)]
    if hilang:
        laporan['MEDAN_KOSONG'].append(f'{nama_fail} [{d.get("status")}]: {hilang}')
    if hilang and d.get('status') == 'DILULUSKAN_DAN_DIKUNCI':
        laporan['DIKUNCI_TAPI_TIDAK_LENGKAP'].append(f'{nama_fail}: {hilang}')

    # 5. Prop merujuk bilik yang wujud
    bilik = {x.get('id') for x in (lk.get('pelan_lantai') or {}).get('susun_atur') or []}
    for o in list((lk.get('prop') or {}).get('ada') or []) + list((lk.get('objek_seks') or {}).get('sedia') or []):
        r = o.get('ruang')
        if r and r != 'LUAR' and bilik and r not in bilik:
            laporan['PROP_RUANG_TIDAK_WUJUD'].append(f'{nama_fail}: {o.get("nama")} di {r}')
        if not r:
            laporan['PROP_TANPA_RUANG'].append(f'{nama_fail}: {o.get("nama")}')

    # 6. Tag watak dalam akses mesti ada dosier
    akses = lk.get('akses') or []
    teks = ' '.join(akses) if isinstance(akses, list) else str(akses)
    for tag in set(re.findall(r'#([a-z]{3,})', teks.lower())):
        if not id_daripada_tag(tag):
            laporan['TAG_TANPA_DOSIER'].append(f'{nama_fail}: #{tag}')

    # 7. Penghuni bilik mesti ada dosier
    for b in lk.get('bilik_dan_penghuni') or []:
        isi = ' '.join(str(b.get(k) or '') for k in b if k != 'ruang')
        for nama in re.findall(r'\b([A-Z][a-z]{2,})\b', isi):
            if nama.lower() not in ('belum', 'diputuskan', 'kosong', 'apabila', 'jika',
                                    'menetap', 'bermalam', 'pindah', 'selepas', 'london',
                                    'bersyarat', 'nota', 'kerja', 'cadangan', 'hanya',
                                    'untuk', 'bahagian', 'rumah', 'sendiri', 'anggota',
                                    'tentera', 'suami', 'isteri', 'anak', 'ibu', 'bapa',
                                    'katil', 'tingkap', 'nama', 'jangan', 'kediaman',
                                    'perpindahan', 'ayah', 'sebelum', 'ketika', 'tetamu',
                                    'sudah', 'tiada', 'masih', 'antara', 'dengan', 'dari',
                                    'pada', 'oleh', 'itu', 'ini', 'dan', 'atau', 'bab', 'varian'):
                if not id_daripada_tag(nama) and not any(nama.lower() in n for n in nama_ke_id):
                    laporan['PENGHUNI_TANPA_DOSIER'].append(f'{nama_fail} {b.get("ruang")}: {nama}')

    # 8. Lot dan varian sepadan peta
    pl = lk.get('pemetaan_lot') or {}
    if pl.get('id_lot'):
        sahih = lot_peta.get(pl['id_lot'])
        if not sahih:
            laporan['LOT_TIADA_DALAM_PETA'].append(f'{nama_fail}: lot {pl["id_lot"]}')
        else:
            if pl.get('varian_rumah') and sahih['varian'] and pl['varian_rumah'] != sahih['varian']:
                laporan['VARIAN_BERCANGGAH_PETA'].append(
                    f'{nama_fail}: fail {pl["varian_rumah"]} vs peta {sahih["varian"]}')
            pv = (lk.get('pelan_lantai') or {}).get('varian_rumah')
            if pv and sahih['varian'] and pv != sahih['varian']:
                laporan['PELAN_BERCANGGAH_PETA'].append(f'{nama_fail}: pelan {pv} vs peta {sahih["varian"]}')
            if pl.get('blok') and str(pl['blok']) != str(sahih['blok']):
                laporan['BLOK_BERCANGGAH_PETA'].append(f'{nama_fail}: {pl["blok"]} vs {sahih["blok"]}')

    # 9. Status pasangan vs dosier
    sp = lk.get('status_pasangan_dalam_pemetaan')
    if sp and (str(sp).startswith('BELUM') or 'BELUM_DIPUTUSKAN' in str(sp)):
        laporan['PASANGAN_BELUM_DIPUTUSKAN'].append(nama_fail)

    # 10. Rujukan LOK lain mesti wujud
    teks_penuh = open(p, encoding='utf-8').read()
    for ruj in set(re.findall(r'(LOK-\d{3})', teks_penuh)):
        if ruj != lid and ruj not in id_wujud and not any(
                ruj in os.path.basename(x) for x in glob.glob(os.path.join(ARKIB, '**', '*.yaml'), recursive=True)):
            laporan['RUJUKAN_LOK_MATI'].append(f'{nama_fail} -> {ruj}')

    # 11. lapuk konsisten
    if lk.get('lapuk') is True and d.get('status') != 'DRAF':
        laporan['LAPUK_TAPI_BUKAN_DRAF'].append(f'{nama_fail} [{d.get("status")}]')

# 12. ID dan pencetus bertindih
for lid, fs in id_terlihat.items():
    if len(fs) > 1:
        laporan['ID_BERTINDIH'].append(f'{lid}: {fs}')
for t, ids in pencetus.items():
    if len(set(ids)) > 1:
        laporan['PENCETUS_BERTINDIH'].append(f'{t}: {sorted(set(ids))}')

# 13. Lot peta yang tiada fail lokasi
lot_berfail = { (baca(p).get('lokasi') or {}).get('pemetaan_lot', {}).get('id_lot') for p in fail }
for lot in lot_peta:
    if lot not in lot_berfail:
        laporan['LOT_TANPA_FAIL_LOKASI'].append(f'{lot} (pemilik {lot_peta[lot]["pemilik"]})')

# 14. Fail lokasi tanpa rujukan dalam indeks
indeks = open(os.path.join(E, '02_KANON', 'PANDUAN_LOKASI.yaml'), encoding='utf-8').read()
for p in fail:
    lid = baca(p).get('id_lokasi')
    if str(lid) not in indeks:
        laporan['TIADA_DALAM_INDEKS'].append(f'{lid} {os.path.basename(p)}')

print(f'fail lokasi: {len(fail)} | dosier: {len(dosier)} | lot peta: {len(lot_peta)}')
print(f'lot peta berfail: {len(lot_berfail)}')
print()
for k in sorted(laporan, key=lambda x: -len(laporan[x])):
    print(f'== {k} ({len(laporan[k])})')
    for x in laporan[k][:14]:
        print('   ', x)
    if len(laporan[k]) > 14:
        print(f'    ... dan {len(laporan[k]) - 14} lagi')
    print()
