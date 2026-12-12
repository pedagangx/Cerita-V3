#!/usr/bin/env python3
from __future__ import annotations

from asas_pelaksanaan import PenghuraiArahan
from copy import deepcopy
from pathlib import Path
import re
from typing import Any

import yaml

from pencari_artifak import azam_rujukan
from kontrak_v16 import wajib, jenis_laluan, hash_pakej
from asas_pelaksanaan import (
    AKAR,
    KegagalanPelaksanaan,
    tulis_yaml_secara_atom,
    padat_data,
    kira_perkataan,
    baca_medan_bersarang,
    baca_yaml,
    relatif,
    laluan_selamat,
    cincangan_sha256_fail,
    cincangan_sha256_teks,
    yaml_tekal,
    waktu_utc_semasa,
)

# Tujuan dibawa penuh ke arahan; siling ini menghalang bajet meletup.
HAD_TUJUAN_AKSARA = 1500


def pengelasan(laluan_fail: str, required: bool) -> tuple[str, str]:
    if laluan_fail.endswith('PANDUAN_INDUK_SISTEM_PENGARANG.md') or laluan_fail.startswith('00_KAWALAN/'):
        return 'L0_SYARAT_TETAP', 'WAJIB_P0'
    if laluan_fail.startswith('01_PROJEK/') or laluan_fail.startswith('03_GAYA/'):
        return 'L1_PROJEK', 'WAJIB_P0' if required else 'P2_KETONJOLAN'
    if laluan_fail.startswith('02_KANON/'):
        return 'L2_CERITA_TETINGKAP', 'P1_KEBERGANTUNGAN'
    if laluan_fail.startswith('05_KEADAAN/') or laluan_fail.startswith('07_ARTIFAK/'):
        return 'L3_ADEGAN_KAPSUL', 'P1_KEBERGANTUNGAN'
    if laluan_fail.startswith('06_BAHAN_RUJUKAN/'):
        return 'L4_TUGAS_RUJUKAN', 'P2_KETONJOLAN'
    if laluan_fail.startswith('04_ENJIN/'):
        return 'L1_PROJEK', 'P1_KEBERGANTUNGAN'
    return 'L4_TUGAS_RUJUKAN', 'P2_KETONJOLAN'


def ekstrak_markdown_tajuk(text: str, tajuk: list[str]) -> str:
    if not tajuk:
        return text
    baris_2 = text.splitlines()
    dipilih_2: list[str] = []
    mahu = {arah.strip().casefold() for arah in tajuk}
    ditemui: set[str] = set()
    aktif_tahap: int | None = None
    aktif = False
    for baris in baris_2:
        padanan_3 = re.match(r"^(#{1,6})\s+(.+?)\s*$", baris)
        if padanan_3:
            tahap = len(padanan_3.group(1))
            tajuk_2 = padanan_3.group(2).strip().casefold()
            if tajuk_2 in mahu:
                ditemui.add(tajuk_2)
                aktif, aktif_tahap = True, tahap
            elif aktif and aktif_tahap is not None and tahap <= aktif_tahap:
                aktif, aktif_tahap = False, None
        if aktif:
            dipilih_2.append(baris)
    tiada = [arah for arah in tajuk if arah.strip().casefold() not in ditemui]
    if tiada:
        raise KegagalanPelaksanaan('RUJUKAN_ARAH_TIDAK_DITEMUI', ", ".join(tiada))
    return "\n".join(dipilih_2).strip() + "\n"


# Permintaan versi terdahulu mungkin masih menamakan medan sebelum penyelarasan bahasa.
MEDAN_TERDAHULU = {
    'droppable': 'boleh_digugurkan',
    'humour': 'jenaka',
    'dasar_indonesianism': 'penggunaan_bentuk_bahasa_Indonesia',
    'watak_lects': 'ragam_bahasa_watak',
    'salam_sejahtera_ejaan': 'ejaan_bahasa_percakapan',
    'salam_sejahtera_dibenarkan': 'bahasa_percakapan_dibenarkan',
    'percuma_tidak_langsung_gaya': 'gaya_wacana_tidak_langsung_bebas',
    'kesinambungan_windows': 'julat_semakan_kesinambungan',
    'dasar_sinesthesia': 'dasar_sinestesia',
    'rumah_lects': 'ragam_bahasa_di_rumah',
    'semasa_lects': 'ragam_bahasa_semasa',
    'masa_lation': 'pelanjutan_masa_penceritaan',
    'kapak': 'paksi',
    'kapak_berubah': 'paksi_yang_berubah',
    'terkini_selekoh': 'giliran_terkini',
    'buka_corak': 'corak_pembukaan',
    'kepala_melompat': 'pertukaran_sudut_pandangan_dalam_adegan',
    'kod_suis': 'peralihan_bahasa',
    'kehormatan': 'panggilan_hormat',
    'meminjam': 'kata_pinjaman',
}


def pilih_kandungan(laluan_fail: Path, pemilih: dict[str, Any], had: dict[str, Any], required: bool) -> tuple[Any, str]:
    suffix = laluan_fail.suffix.lower()
    if suffix in {".yaml", ".yml"}:
        data = baca_yaml(laluan_fail)
        yaml_laluan = pemilih.get('yaml_laluan', [])
        if yaml_laluan:
            dipilih = {}
            tiada = object()
            for medan in yaml_laluan:
                nama = medan
                nilai = baca_medan_bersarang(data, medan, default=tiada)
                if nilai is tiada:
                    nama = '.'.join(MEDAN_TERDAHULU.get(bahagian, bahagian) for bahagian in medan.split('.'))
                    nilai = baca_medan_bersarang(data, nama, default=tiada)
                if nilai is tiada:
                    raise KegagalanPelaksanaan('YAML_PEMILIH_TIDAK_DITEMUI', f"{relatif(laluan_fail)}::{medan}")
                dipilih[nama] = nilai
            return padat_data(dipilih), 'YAML_LALUAN'
        return padat_data(data), 'PENUH_PADAT_YAML'
    text = laluan_fail.read_text(encoding="utf-8")
    tajuk = pemilih.get('tajuk_markdown', [])
    if tajuk:
        text = ekstrak_markdown_tajuk(text, tajuk)
        if len(text) > int(had['maksimum_dipilih_rujukan_aksara']):
            raise KegagalanPelaksanaan('DIPILIH_RUJUKAN_JUGA_BESAR', relatif(laluan_fail))
        return text, 'TAJUK_MARKDOWN'
    maksimum = int(had['maksimum_tidak_dipilih_markdown_aksara'])
    if len(text) > maksimum:
        kod = 'WAJIB_RUJUKAN_PEMILIH' if required else 'PILIHAN_RUJUKAN_PEMILIH'
        raise KegagalanPelaksanaan(kod, f"{relatif(laluan_fail)} mengandungi {len(text)} aksara. Hadnya {maksimum} aksara.")
    return text, 'PENUH_MARKDOWN'


def azam_laluan(permintaan: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    senarai_2 = baca_yaml('00_KAWALAN/DAFTAR_LALUAN.yaml')
    laluan_3 = senarai_2.get('laluan', {})
    id_laluan = permintaan.get('id_laluan')
    if not id_laluan and permintaan.get('pencetus'):
        pencetus = baca_yaml('00_KAWALAN/INDEKS_PENCETUS.yaml').get('pencetus', {}).get(permintaan['pencetus'])
        id_laluan = pencetus.get('id_laluan') if pencetus else None
    if id_laluan not in laluan_3:
        raise KegagalanPelaksanaan('LALUAN_TIDAK_DITEMUI', str(id_laluan or permintaan.get('pencetus')))
    if permintaan.get('pencetus'):
        mapping=baca_yaml('00_KAWALAN/INDEKS_PENCETUS.yaml')['pencetus'].get(permintaan['pencetus'],{})
        wajib(mapping.get('id_laluan')==id_laluan,'PENCETUS_LALUAN_TIDAK_SEPADAN',permintaan['pencetus'])
    return id_laluan, laluan_3[id_laluan]


def profil_muat(id_profil: str | None) -> tuple[str, dict[str, Any]]:
    projek = baca_yaml('01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml')
    dipilih_2 = id_profil or projek['profil_aktif']
    profil_2 = baca_yaml('00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml').get('profil', {})
    if dipilih_2 not in profil_2:
        raise KegagalanPelaksanaan('MODEL_PROFIL_TIDAK_DITEMUI', dipilih_2)
    return dipilih_2, profil_2[dipilih_2]


def bina_konteks_pakej(permintaan_laluan_fail: str | Path, id_profil: str | None = None) -> dict[str, Any]:
    from storan_berjurnal import kunci_projek
    with kunci_projek(): return _bina(permintaan_laluan_fail, id_profil)

def _bina(permintaan_laluan_fail, id_profil):
    permintaan = baca_yaml(permintaan_laluan_fail) or {}
    wajib(type(permintaan) is dict, 'PERMINTAAN_SKEMA_TIDAK_SAH', 'Objek diperlukan')
    for key in ('id_laluan','pencetus','id_pakej','id_permintaan','profil_model','jenis_sasaran_artifak'):
        wajib(key not in permintaan or type(permintaan[key]) is str,'PERMINTAAN_JENIS_TIDAK_SAH',key)
    for key in ('dasar_penyedia','tugas','pengaktifan_bendera','pemilih_sumber','keutamaan_mengatasi','had_keluaran','rintis'):
        wajib(key not in permintaan or type(permintaan[key]) is dict,'PERMINTAAN_JENIS_TIDAK_SAH',key)
    for key in ('artifak_rujukan','profil_dialek','id_rujukan','rujukan_tambahan','peraturan_dilindungi'):
        wajib(key not in permintaan or type(permintaan[key]) is list,'PERMINTAAN_JENIS_TIDAK_SAH',key)
    wajib(all(type(x) is dict for x in permintaan.get('artifak_rujukan',[])),'ARTIFAK_RUJ_TIDAK_SAH','')
    id_laluan, laluan_2 = azam_laluan(permintaan)
    jenis=jenis_laluan(id_laluan,permintaan.get('jenis_sasaran_artifak'))
    from penyemak_syarat_pelaksanaan import sahkan_syarat
    syarat=sahkan_syarat(id_laluan,str(permintaan_laluan_fail))
    wajib(syarat['status']=='LULUS','SYARAT_PELAKSANAAN_GAGAL',syarat['hasil'])
    profiles=baca_yaml('00_KAWALAN/PROFIL_BACAAN_TUGAS_V16.yaml')['profil']
    reading=profiles[id_laluan]
    laluan_2=deepcopy(laluan_2)
    laluan_2['urutan_bacaan_wajib']=reading['wajib']
    laluan_2['masukan_bersyarat']=reading['bersyarat']
    laluan_2['pemilih_lalai']=reading['pemilih']
    laluan_2['enjin']=reading['enjin']
    task=deepcopy(permintaan.get('tugas',{}))
    wajib(type(task) is dict,'TUGAS_TIDAK_SAH','Objek diperlukan')
    from kontrak_v16 import teks
    teks(task.get('id_tugas'),'tugas.id_tugas')
    teks(task.get('tujuan') or task.get('arahan_kerja'),'tugas.tujuan / arahan_kerja')
    # Tujuan dibawa penuh ke arahan, jadi ia mesti ada siling. Tanpanya, adegan
    # besar menyekat bajet walaupun tiada lagi sumber P2/P3 boleh digugurkan.
    _tujuan = task.get('tujuan') or ''
    wajib(len(_tujuan) <= HAD_TUJUAN_AKSARA,'TUGAS_TUJUAN_TERLALU_PANJANG',
          f'{len(_tujuan)} aksara, had {HAD_TUJUAN_AKSARA}. Pecahkan kepada beberapa tugas.')
    if jenis=='SEGMEN_PROSA':
        segment=permintaan.get('segmen')
        wajib(type(segment) is dict and set(segment)=={'indeks','senarai_id_detik','segmen_terakhir'},'SEGMEN_SKEMA_TIDAK_SAH',segment)
        wajib(type(segment['indeks']) is int and segment['indeks']>0,'SEGMEN_INDEKS_TIDAK_SAH',segment['indeks'])
        wajib(type(segment['segmen_terakhir']) is bool,'SEGMEN_BOOLEAN_TIDAK_SAH','segmen_terakhir')
        beats=segment['senarai_id_detik']
        wajib(type(beats) is list and bool(beats) and all(type(x) is str and x for x in beats),'SEGMEN_DETIK_TIDAK_SAH',beats)
        wajib(len(beats)==len(set(beats)),'DETIK_PENDUA',beats)
    id_profil_dipilih, profil = profil_muat(id_profil or permintaan.get('profil_model'))
    dasar = baca_yaml('00_KAWALAN/DASAR_KONTEKS.yaml')
    had = dict(dasar['had'])
    # Laluan rujukan boleh menaikkan had bagi SATU fail tunggal apabila tujuan laluan itu
    # sememangnya satu fail besar (cth. panduan induk bahasa, katalog kedudukan). Tanpa ini
    # laluan sedemikian mustahil berfungsi: sumber utamanya sentiasa melebihi had dan
    # laluan itu DISEKAT. Had mutlak pakej (`mutlak_pakej_aksara`) tidak berubah.
    if laluan_2.get('had_pemilihan_aksara'):
        _had_laluan = int(laluan_2['had_pemilihan_aksara'])
        had['maksimum_dipilih_rujukan_aksara'] = _had_laluan
        had['maksimum_tidak_dipilih_markdown_aksara'] = _had_laluan
    # Laluan penyelenggaraan (audit penuh, analisis kesan, pindaan kesinambungan) sememangnya
    # memerlukan daftar fail penuh. Had mutlak dinaikkan secara TERANG oleh laluan itu sahaja,
    # bukan secara global, supaya laluan penulisan kekal berdisiplin.
    if laluan_2.get('had_mutlak_pakej_aksara'):
        had['mutlak_pakej_aksara'] = int(laluan_2['had_mutlak_pakej_aksara'])
    flags = deepcopy(permintaan.get('pengaktifan_bendera', {}))
    pemilih_2 = deepcopy(permintaan.get('pemilih_sumber', {}))
    wajib(type(flags) is dict and all(type(v) is bool for v in flags.values()),'BENDERA_TIDAK_SAH',flags)
    wajib(type(pemilih_2) is dict,'PEMILIH_TIDAK_SAH','Objek diperlukan')
    wajib(all(type(k) is str and type(v) is dict for k,v in pemilih_2.items()),'PEMILIH_TIDAK_SAH','Laluan teks dan objek pemilih diperlukan')
    for path,selector in pemilih_2.items():
        wajib(set(selector)<={'yaml_laluan','tajuk_markdown'},'PEMILIH_MEDAN_TIDAK_SAH',path)
        wajib(all(type(v) is list and all(type(x) is str and x for x in v) for v in selector.values()),'PEMILIH_JENIS_TIDAK_SAH',path)
    supported_flags={x['apabila'] for x in reading['bersyarat']}|{'dialog_dialek_kedah','adegan_ialah_intim'}
    wajib(not {k for k,v in flags.items() if v and k not in supported_flags},'BENDERA_BELUM_DISOKONG',sorted(k for k,v in flags.items() if v and k not in supported_flags))
    if id_laluan=='LALUAN-ADEGAN-PROSA':
        selected_ids=[]
        for p in pemilih_2:
            if p.startswith('02_KANON/PANDUAN_WATAK/'):
                entity=baca_yaml(p);wid=entity.get('id_watak')
                if wid:selected_ids.append(wid)
        wajib(type(task.get('id_watak')) is list and bool(task['id_watak']) and set(task['id_watak'])<=set(selected_ids),'FAIL_WATAK_ADEGAN_WAJIB','Pilih fail setiap watak melalui pemilih_sumber')
        wajib(not permintaan.get('konteks_dalam_permintaan'),'KONTEKS_SEBARIS_PROSA_TIDAK_DIBENARKAN','Gunakan kontrak adegan dan keadaan yang disahkan')
    flags['watak_diperlukan']=flags.get('watak_diperlukan',False) or any(k.startswith('02_KANON/PANDUAN_WATAK/') for k in pemilih_2)
    flags['lokasi_diperlukan']=flags.get('lokasi_diperlukan',False) or any(k.startswith('02_KANON/PANDUAN_LOKASI/') for k in pemilih_2)
    # Pemilih lalai laluan: dipakai apabila permintaan tidak menyatakan pemilihan bagi fail itu.
    pemilih_lalai = laluan_2.get('pemilih_lalai', {})
    senarai_sumber_ke_muat: list[tuple[str, bool, str]] = []
    for laluan_fail in laluan_2.get('urutan_bacaan_wajib', []):
        senarai_sumber_ke_muat.append((laluan_fail, True, 'WAJIB_LALUAN'))
    # Peta penempatan ialah kanon kebergantungan bagi setiap lokasi kampung.
    # Muat sekali sahaja apabila fail lokasi kampung dipilih untuk tugasan.
    if any(p.startswith('02_KANON/PANDUAN_LOKASI/FELDA_JITRA/') for p in pemilih_2):
        senarai_sumber_ke_muat.append((
            '02_KANON/PETA_PENEMPATAN_FELDA.yaml', True, 'PETA_LOKASI_KAMPUNG'
        ))
    if id_laluan=='LALUAN-KEINTIMAN-ADEGAN' or flags.get('adegan_ialah_intim'):
        katalog=baca_yaml('00_KAWALAN/KATALOG_PETIKAN_ADEGAN.yaml')['petikan']
        peserta=task.get('id_watak',[])
        wajib(isinstance(peserta,list) and len(set(peserta))>=2,'PESERTA_WAJIB',peserta)
        for topik in permintaan.get('fokus_deria',['kamera','peralihan']):
            wajib(topik in katalog,'FOKUS_DERIA_TIDAK_DIKENALI',topik)
            item=katalog[topik];path='06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/'+item['fail']
            tajuk=item['tajuk']
            if topik=='posisi' and permintaan.get('id_posisi'):
                code=permintaan['id_posisi']
                wajib(isinstance(code,str) and re.fullmatch(r'PF[0-9]{2}',code),'ID_POSISI_TIDAK_SAH',code)
                tajuk=[l[4:] for l in laluan_selamat(path).read_text().splitlines() if l.startswith('### '+code+' — ')]
                wajib(len(tajuk)==1,'ID_POSISI_TIDAK_DITEMUI',code)
            pemilih_lalai.setdefault(path,{}).setdefault('tajuk_markdown',[]).extend(tajuk)
            if path not in [s[0] for s in senarai_sumber_ke_muat]:
                senarai_sumber_ke_muat.append((path,True,'FOKUS_ADEGAN'))
    enjin = laluan_2.get('enjin')
    if enjin and enjin not in [butiran_2[0] for butiran_2 in senarai_sumber_ke_muat]:
        senarai_sumber_ke_muat.append((enjin, True, 'ENJIN_LALUAN'))
    for butiran_2 in laluan_2.get('masukan_bersyarat', []):
        if flags.get(butiran_2.get('apabila')) is True:
            senarai_sumber_ke_muat.append((butiran_2['laluan_fail'], True, f"KEADAAN_SEMASA:{butiran_2['apabila']}"))
    dialects=permintaan.get('profil_dialek',[])
    wajib(type(dialects) is list,'PROFIL_DIALEK_TIDAK_SAH',dialects)
    if flags.get('dialog_dialek_kedah') is True and 'kedah' not in dialects: dialects.append('kedah')
    for dialect in dialects:
        wajib(type(dialect) is str and re.fullmatch(r'[a-z0-9_-]+',dialect),'PROFIL_DIALEK_TIDAK_SAH',dialect)
        path=f'06_BAHAN_RUJUKAN/BAHASA/PROFIL_DIALEK/{dialect}.yaml'
        wajib(laluan_selamat(path).is_file(),'PROFIL_DIALEK_TIDAK_DITEMUI',dialect)
        senarai_sumber_ke_muat.append((path,True,'DIALEK_DIPILIH'))

    refs=permintaan.get('artifak_rujukan',[])
    wajib(type(refs) is list,'ARTIFAK_RUJ_TIDAK_SAH','Senarai diperlukan')
    for ref in refs:
        wajib(type(ref) is dict and type(ref.get('versi')) is int and ref['versi']>0,'ARTIFAK_VERSI_TEPAT_WAJIB',ref)
    diselesaikan_artifak = azam_rujukan(refs) if refs else []
    if id_laluan=='LALUAN-ADEGAN-PROSA':
        contract=next(x for x in diselesaikan_artifak if x['peranan']=='sumber_rujukan_adegan_kontrak')
        content=contract['data']['kandungan']
        for key in ('id_bab','id_adegan','urutan_adegan'):
            wajib(task.get(key)==content.get(key),'TUGAS_KONTRAK_TIDAK_SEPADAN',key)
        wajib(task.get('id_kontrak_adegan_sumber')==contract['id_dokumen'],'TUGAS_KONTRAK_TIDAK_SEPADAN','id_kontrak')
        from memori_naratif import masa_iso
        wajib(masa_iso(task.get('masa'))==masa_iso(content.get('mula_pada')),'MASA_KONTRAK_TIDAK_SEPADAN','')
        wajib(task.get('pov')==content.get('sudut_pandangan_watak'),'POV_KONTRAK_TIDAK_SEPADAN','')
        beat_ids=[x['id_detik'] for x in content['detik_peta']]
        requested=permintaan.get('segmen',{}).get('senarai_id_detik',[])
        wajib(bool(requested) and all(x in beat_ids for x in requested),'DETIK_KONTRAK_TIDAK_SEPADAN',requested)
        positions=[beat_ids.index(x) for x in requested]
        wajib(positions==list(range(positions[0],positions[0]+len(positions))),'DETIK_KONTRAK_TIDAK_BERTURUTAN',requested)
        task['urutan_detik_kontrak']=beat_ids
    if id_laluan=='LALUAN-PLOT-TERPERINCI':
        parent=next(x for x in diselesaikan_artifak if x['peranan']=='sumber_rujukan_plot_ringkas')
        task['id_sumber_rujukan_ringkas_plot']=parent['id_dokumen']
    artifak_laluan = {butiran_2['laluan_fail'] for butiran_2 in diselesaikan_artifak}
    rekod_3: list[dict[str, Any]] = []
    if jenis=='SEGMEN_PROSA' and permintaan['segmen']['indeks']>1:
        previous=permintaan.get('segmen_sebelum')
        wajib(type(previous) is dict and set(previous)=={'laluan_fail','sha256'},'SEGMEN_SEBELUM_WAJIB','Rujuk fail segmen terdahulu dan hash tepat')
        from kontrak_v16 import destinasi_draf
        from asas_pelaksanaan import cincangan_json
        path=destinasi_draf(previous['laluan_fail'])
        wajib(cincangan_sha256_fail(path)==previous['sha256'],'SEGMEN_SEBELUM_LAPUK',str(path))
        data=baca_yaml(path);c=data.get('kandungan',{});g=data.get('gambaran_masukan',{})
        wajib(data.get('jenis_artifak')=='SEGMEN_PROSA' and data.get('status')=='DRAF' and c.get('segmen_terakhir') is False,'SEGMEN_SEBELUM_TIDAK_SAH','')
        wajib(c.get('indeks_segmen')==permintaan['segmen']['indeks']-1,'SEGMEN_SEBELUM_INDEKS_TIDAK_SAH','')
        for key in ('id_bab','id_adegan','urutan_bab','urutan_adegan','id_kontrak_adegan_sumber'):
            wajib(c.get(key)==task.get(key),'SEGMEN_SEBELUM_IDENTITI_TIDAK_SEPADAN',key)
        branch=task.get('id_cabang','RINTIS' if id_laluan=='LALUAN-RINTIS-PERCUBAAN' else 'UTAMA')
        wajib(g.get('id_cabang')==branch and g.get('id_projek')==baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')['id_projek'],'SEGMEN_SEBELUM_CABANG_TIDAK_SEPADAN','')
        for source in g.get('versi_sumber',[]):
            wajib(cincangan_sha256_fail(source['laluan_fail'])==source['sha256'],'SEGMEN_SEBELUM_SUMBER_LAPUK',source['laluan_fail'])
        capsule=c.get('kapsul_sambungan');wajib(type(capsule) is dict and bool(capsule),'SAMBUNGAN_KAPSUL_TIADA','')
        digest=cincangan_json(capsule)
        wajib(task.get('kapsul_sebelum_sha256',digest)==digest,'KAPSUL_RANTAI_TIDAK_SEPADAN','')
        task['kapsul_sebelum_sha256']=digest
        chosen={'kapsul_sambungan':capsule,'segmen_prosa_sebelum':c['segmen_prosa'],'senarai_id_detik':c['senarai_id_detik']}
        text=yaml_tekal(chosen)
        rekod_3.append({'laluan_fail':relatif(path),'sha256':previous['sha256'],'kandungan':chosen,'lapisan':'L3_ADEGAN_KAPSUL','keutamaan':'P1_KEBERGANTUNGAN','sebab':'SEGMEN_SEBELUM_TEPAT','pemilihan':'KAPSUL_DAN_SEGMEN_SEBELUM','aksara':len(text),'perkataan':kira_perkataan(text)})
    tidak_diketahui: list[dict[str, Any]] = []
    penyekat: list[dict[str, Any]] = []
    dilihat: set[str] = set()

    # Rujukan tambahan atas permintaan: perpustakaan kraf (1.3 juta aksara) tidak boleh dimuat
    # secara lalai, jadi permintaan perlu boleh menarik seksyen tertentu. Hanya 06_BAHAN_RUJUKAN/
    # dibenarkan supaya kanon tidak boleh ditarik keluar daripada laluannya. P2_KETONJOLAN:
    # boleh digugurkan jika pakej melebihi had, dan pengguguran itu direkodkan.
    additions=deepcopy(permintaan.get('rujukan_tambahan') or [])
    if permintaan.get('id_rujukan'):
        from katalog_rujukan import pilih
        additions.extend(pilih(permintaan['id_rujukan']))
    for tambahan in additions:
        if isinstance(tambahan, str):
            laluan_tambahan, _, tajuk_tambahan = tambahan.partition('#')
            tambahan = {
                'laluan_fail': laluan_tambahan.strip(),
                'tajuk_markdown': [tajuk_tambahan.strip()] if tajuk_tambahan.strip() else [],
            }
        if not isinstance(tambahan, dict):
            penyekat.append({'kod': 'RUJUKAN_TAMBAHAN_TIDAK_SAH', 'nilai': repr(tambahan)})
            continue
        laluan_tambahan = relatif(str(tambahan.get('laluan_fail') or '').strip())
        if not laluan_tambahan.startswith('06_BAHAN_RUJUKAN/'):
            penyekat.append({
                'kod': 'RUJUKAN_TAMBAHAN_DI_LUAR_PERPUSTAKAAN',
                'laluan_fail': laluan_tambahan,
                'sebab': '`rujukan_tambahan` hanya boleh menarik daripada 06_BAHAN_RUJUKAN/. Kanon dan keadaan mesti masuk melalui laluan yang menetapkannya.',
            })
            continue
        if not laluan_selamat(laluan_tambahan).is_file():
            penyekat.append({'kod': 'RUJUKAN_TAMBAHAN_TIDAK_DITEMUI', 'laluan_fail': laluan_tambahan})
            continue
        wajib(bool(tambahan.get('tajuk_markdown') or tambahan.get('yaml_laluan')), 'RUJUKAN_PETIKAN_WAJIB', laluan_tambahan)
        selector=pemilih_2.setdefault(laluan_tambahan,{})
        for key in ('tajuk_markdown','yaml_laluan'):
            values=tambahan.get(key,[])
            wajib(type(values) is list and all(type(v) is str for v in values),'PEMILIH_TIDAK_SAH',laluan_tambahan)
            if values:selector[key]=list(dict.fromkeys(selector.get(key,[])+values))
        if laluan_tambahan not in [butiran_2[0] for butiran_2 in senarai_sumber_ke_muat]:
            senarai_sumber_ke_muat.append((laluan_tambahan, tambahan.get('wajib') is True, 'RUJUKAN_TAMBAHAN_PERMINTAAN'))

    # Laluan yang dipilih adalah sebahagian daripada masukan boleh laku walaupun penuh
    # penghalaan senarai tidak boleh dibuang ke dalam konteks model.
    senarai_laluan_fail = laluan_selamat('00_KAWALAN/DAFTAR_LALUAN.yaml', must_exist=True)
    # `pemilih_lalai` ialah konfigurasi pembina (fail mana yang dimuat, bahagian mana),
    # bukan konteks naratif. Ia tidak pernah berguna kepada model, jadi jangan sematkan
    # ke dalam pakej — ia hanya membesarkan pakej tanpa menambah maklumat.
    laluan_unjuran = {'id_laluan': id_laluan, 'laluan': padat_data({k: v for k, v in laluan_2.items() if k != 'pemilih_lalai'})}
    laluan_dirender = yaml_tekal(laluan_unjuran)
    rekod_3.append({
        'laluan_fail': '00_KAWALAN/DAFTAR_LALUAN.yaml',
        'lapisan': 'L0_SYARAT_TETAP',
        'keutamaan': 'WAJIB_P0',
        'sebab': 'DIPILIH_LALUAN_UNJURAN',
        "sha256": cincangan_sha256_fail(senarai_laluan_fail),
        'pemilihan': f"YAML_LALUAN:{id_laluan}",
        'aksara': len(laluan_dirender),
        'perkataan': kira_perkataan(laluan_dirender),
        'kandungan': laluan_unjuran,
    })
    dilihat.add('00_KAWALAN/DAFTAR_LALUAN.yaml')

    if permintaan.get('pencetus'):
        pencetus_laluan_fail = laluan_selamat('00_KAWALAN/INDEKS_PENCETUS.yaml', must_exist=True)
        indeks_pencetus = baca_yaml(pencetus_laluan_fail).get('pencetus', {})
        pencetus_unjuran = {'pencetus': permintaan['pencetus'], 'padanan': indeks_pencetus.get(permintaan['pencetus'])}
        pencetus_dirender = yaml_tekal(pencetus_unjuran)
        rekod_3.append({
            'laluan_fail': '00_KAWALAN/INDEKS_PENCETUS.yaml',
            'lapisan': 'L0_SYARAT_TETAP',
            'keutamaan': 'WAJIB_P0',
            'sebab': 'DIPILIH_PENCETUS_UNJURAN',
            "sha256": cincangan_sha256_fail(pencetus_laluan_fail),
            'pemilihan': f"YAML_PENCETUS:{permintaan['pencetus']}",
            'aksara': len(pencetus_dirender),
            'perkataan': kira_perkataan(pencetus_dirender),
            'kandungan': pencetus_unjuran,
        })
        dilihat.add('00_KAWALAN/INDEKS_PENCETUS.yaml')

    # Keadaan adegan diunjurkan mengikut peserta, POV dan masa, bukan seluruh lejar.
    if id_laluan in ('LALUAN-ADEGAN-RANCANGAN','LALUAN-ADEGAN-PROSA','LALUAN-KEINTIMAN-ADEGAN'):
        from memori_naratif import snapshot
        for entry in snapshot(task,prosa=id_laluan=='LALUAN-ADEGAN-PROSA'):
            text=yaml_tekal(entry['kandungan'])
            rekod_3.append({**entry,'lapisan':'L3_ADEGAN_KAPSUL','keutamaan':'P1_KEBERGANTUNGAN','sebab':'SNAPSHOT_PESERTA_MASA_POV',
                'pemilihan':'UNJURAN_ADEGAN','aksara':len(text),'perkataan':kira_perkataan(text)})
            dilihat.add(entry['laluan_fail'])
            senarai_sumber_ke_muat.append((entry['laluan_fail'],True,'SNAPSHOT_ADEGAN'))
    for diisytiharkan_laluan_fail, required, sebab in senarai_sumber_ke_muat:
        if diisytiharkan_laluan_fail in dilihat:
            continue
        dilihat.add(diisytiharkan_laluan_fail)
        sasaran = laluan_selamat(diisytiharkan_laluan_fail, must_exist=True)
        if relatif(sasaran).startswith('07_ARTIFAK/'):
            wajib(False,'ARTIFAK_MESTI_RUJUK_ID_TEPAT',diisytiharkan_laluan_fail)
        if sasaran.is_dir():
            padanan_5 = [butiran_2 for butiran_2 in diselesaikan_artifak if laluan_selamat(butiran_2['laluan_fail']).is_relative_to(sasaran)]
            if padanan_5:
                continue
            # Masukan direktori: muatkan fail di dalamnya. Jika permintaan menyenaraikan
            # fail tertentu dari direktori ini dalam pemilih_sumber, hanya fail itu dimuatkan;
            # jika tidak, semua fail .yaml/.md dimuatkan.
            semua_anak = sorted(
                p for p in sasaran.rglob('*')
                if p.is_file() and p.suffix in {'.yaml', '.md'}
            )
            dipilih_anak = [p for p in semua_anak if p.relative_to(AKAR).as_posix() in pemilih_2]
            lalai_dir = pemilih_lalai.get(diisytiharkan_laluan_fail)
            dari_lalai_dir = False
            if not dipilih_anak and isinstance(lalai_dir, list):
                dipilih_anak = [p for p in semua_anak if p.relative_to(AKAR).as_posix() in lalai_dir]
                dari_lalai_dir = True
            anak = dipilih_anak
            if not anak:
                # Laluan boleh menetapkan direktori yang WAJIB dinamakan dalam permintaan.
                # Direktori sedemikian menjadi penyekat, bukan sekadar amaran, supaya
                # pakej tidak boleh terbina tanpa kanon bagi entiti yang terlibat.
                wajib_dinamakan = required
                if wajib_dinamakan:
                    penyekat.append({
                        'kod': 'DIREKTORI_WAJIB_DINAMAKAN',
                        'laluan_fail': diisytiharkan_laluan_fail,
                        'sebab': 'Laluan ini menetapkan direktori ini mesti dinamakan dalam pemilih_sumber permintaan. Tiada fail dipilih — pakej ditolak supaya tiada entiti ditulis tanpa kanon.',
                    })
                elif dari_lalai_dir:
                    tidak_diketahui.append({
                        'laluan_fail': diisytiharkan_laluan_fail,
                        'kod': 'TIADA_ANAK_DIPILIH_LALAI',
                        'sebab': 'Tiada fail dalam direktori ini dipilih secara lalai. Namakan fail yang diperlukan dalam pemilih_sumber permintaan.',
                    })
                else:
                    penyekat.append({
                        'kod': 'WAJIB_TEPAT_ARTIFAK_RUJ',
                        'laluan_fail': diisytiharkan_laluan_fail,
                        'sebab': 'Masukan direktori tidak mengandungi fail yang boleh dimuatkan.',
                    })
                continue
            for anak_laluan in anak:
                rel = anak_laluan.relative_to(AKAR).as_posix()
                if rel not in dilihat:
                    senarai_sumber_ke_muat.append((rel, required, f"DIREKTORI:{diisytiharkan_laluan_fail}"))
            continue
        lapisan, keutamaan = pengelasan(diisytiharkan_laluan_fail, required)
        pengecualian = permintaan.get('keutamaan_mengatasi', {}).get(diisytiharkan_laluan_fail)
        if pengecualian:
            wajib(not required and keutamaan not in ('WAJIB_P0','P1_KEBERGANTUNGAN'),'KEUTAMAAN_WAJIB_DILINDUNGI',diisytiharkan_laluan_fail)
            wajib(pengecualian in ('P2_KETONJOLAN','P3_PADA_TUNTUTAN'),'KEUTAMAAN_TIDAK_SAH',pengecualian)
            keutamaan = pengecualian
        pemilih_fail = pemilih_2.get(diisytiharkan_laluan_fail)
        is_entity=any(diisytiharkan_laluan_fail.startswith(x) for x in ('02_KANON/PANDUAN_WATAK/','02_KANON/PANDUAN_LOKASI/'))
        if required and not is_entity and sebab!='RUJUKAN_TAMBAHAN_PERMINTAAN':
            if pemilih_fail is not None:
                wajib(pemilih_fail==pemilih_lalai.get(diisytiharkan_laluan_fail,{}),'PEMILIH_SUMBER_WAJIB_DILINDUNGI',diisytiharkan_laluan_fail)
        dari_lalai = False
        if pemilih_fail is None and diisytiharkan_laluan_fail in pemilih_lalai:
            pemilih_fail = pemilih_lalai[diisytiharkan_laluan_fail]
            dari_lalai = True
        if is_entity:
            entity=baca_yaml(sasaran)
            root='watak' if 'watak' in entity else 'lokasi'
            # Medan minimum: identiti dan suara. Bagi watak, medan intim dan
            # penampilan ditambah kerana ia dipakai semasa menulis adegan.
            if root=='watak':
                minimal=['nama_penuh','kelahiran_tarikh','nama_panggilan','peranan',
                         'suara_penanda','profil_dialek','panggilan','status_hubungan',
                         'stabil_rupa','pakaian','psikologi_intim','fizikal_intim','batas']
            else:
                minimal=['nama_lokasi','penerangan_fizikal','akses','pintu_keluar']
            paths=[root+'.'+name for name in minimal if name in entity.get(root,{})]
            paths+=['id_watak'] if 'id_watak' in entity else ['id_lokasi'] if 'id_lokasi' in entity else []
            paths+=list((pemilih_fail or {}).get('yaml_laluan',[]))
            wajib(bool(paths),'MEDAN_ENTITI_TIADA',diisytiharkan_laluan_fail)
            pemilih_fail={'yaml_laluan':list(dict.fromkeys(paths))}
        try:
            kandungan, pemilihan = pilih_kandungan(sasaran, pemilih_fail or {}, had, required)
            if dari_lalai:
                pemilihan = f"{pemilihan}:PEMILIH_LALAI_LALUAN"
        except KegagalanPelaksanaan as exc:
            rekod = {'laluan_fail': diisytiharkan_laluan_fail, 'kod': exc.kod, 'sebab': exc.mesej}
            if required or keutamaan in {'WAJIB_P0', 'P1_KEBERGANTUNGAN'}:
                penyekat.append(rekod)
            else:
                tidak_diketahui.append(rekod)
            continue
        teks_yang_diolah = kandungan if isinstance(kandungan, str) else yaml_tekal(kandungan)
        rekod_3.append({
            'laluan_fail': diisytiharkan_laluan_fail,
            'lapisan': lapisan,
            'keutamaan': 'P1_KEBERGANTUNGAN' if required and keutamaan.startswith('P2') else keutamaan,
            'sebab': sebab,
            "sha256": cincangan_sha256_fail(sasaran),
            'pemilihan': pemilihan,
            'aksara': len(teks_yang_diolah),
            'perkataan': kira_perkataan(teks_yang_diolah),
            'kandungan': kandungan,
        })

    for artifak in diselesaikan_artifak:
        if artifak['laluan_fail'] in artifak_laluan and artifak['laluan_fail'] not in dilihat:
            laluan_fail = laluan_selamat(artifak['laluan_fail'], must_exist=True)
            kandungan = padat_data(artifak["data"])
            if jenis=='SEGMEN_PROSA' and artifak['jenis_artifak']=='RANCANGAN_ADEGAN_INTIM':
                wajib(flags.get('adegan_ialah_intim') is True,'BENDERA_INTIM_WAJIB','Semak kelayakan untuk pelan intim')
                isi=artifak['data']['kandungan']
                wajib(isi['id_adegan']==task.get('id_adegan'),'PELAN_ADEGAN_BERCANGGAH',isi['id_adegan'])
                ids=permintaan['segmen']['senarai_id_detik']
                detik=[d for d in isi['kamera_detik'] if d['pov']==task.get('pov') and d['id_detik'] in ids]
                wajib([d['id_detik'] for d in detik]==ids,'PELAN_DETIK_POV_BERCANGGAH',ids)
                kandungan={'id_adegan':isi['id_adegan'],'kamera_detik':detik,'arka_watak':[a for a in isi['arka_watak'] if a['watak']==task['pov']]}
            teks_yang_diolah = yaml_tekal(kandungan)
            rekod_3.append({
                'laluan_fail': artifak['laluan_fail'],
                'lapisan': 'L3_ADEGAN_KAPSUL',
                'keutamaan': 'P1_KEBERGANTUNGAN',
                'sebab': f"ARTIFAK_PERANAN:{artifak['peranan']}",
                "sha256": artifak["sha256"],
                'pemilihan': f"TEPAT_ARTIFAK:{artifak['id_dokumen']}@{artifak['versi']}",
                'aksara': len(teks_yang_diolah),
                'perkataan': kira_perkataan(teks_yang_diolah),
                'kandungan': kandungan,
            })

    konteks_dalam_permintaan = deepcopy(permintaan.get('konteks_dalam_permintaan', {}))
    if konteks_dalam_permintaan:
        dalam_talian_teks = yaml_tekal(konteks_dalam_permintaan)
        rekod_3.append({
            'laluan_fail': 'KONTEKS_DALAM_PERMINTAAN',
            'lapisan': 'L3_ADEGAN_KAPSUL',
            'keutamaan': 'WAJIB_P0',
            'sebab': 'KONTEKS_CADANGAN_BUKAN_KANON' if id_laluan!='LALUAN-RINTIS-PERCUBAAN' else 'RINTIS_BUKAN_KANON',
            "sha256": cincangan_sha256_teks(dalam_talian_teks),
            'pemilihan': 'SELURUH_KANDUNGAN_PERMINTAAN',
            'aksara': len(dalam_talian_teks),
            'perkataan': kira_perkataan(dalam_talian_teks),
            'kandungan': konteks_dalam_permintaan,
        })

    total_aksara = sum(butiran_2['aksara'] for butiran_2 in rekod_3)
    total_perkataan = sum(butiran_2['perkataan'] for butiran_2 in rekod_3)
    mutlak = int(had['mutlak_pakej_aksara'])
    if total_aksara > mutlak:
        for calon in sorted(
            [butiran_2 for butiran_2 in rekod_3 if butiran_2['keutamaan'] in {'P2_KETONJOLAN', 'P3_PADA_TUNTUTAN'}],
            key=lambda butiran_2: butiran_2['aksara'],
            reverse=True,
        ):
            rekod_3.remove(calon)
            tidak_diketahui.append({'laluan_fail': calon['laluan_fail'], 'kod': 'DIGUGURKAN_UNTUK_PAKEJ_PERUNTUKAN'})
            total_aksara -= calon['aksara']
            total_perkataan -= calon['perkataan']
            if total_aksara <= mutlak:
                break
    if total_aksara > mutlak:
        penyekat.append({'kod': 'KONTEKS_MELEBIHI_HAD', 'aksara': total_aksara, 'had': mutlak})

    peruntukan_keluaran = deepcopy(profil['peruntukan_keluaran'])
    if not peruntukan_keluaran.get("unit"):
        penyekat.append({'kod': 'WAJIB_KELUARAN_UNIT'})
    diisytiharkan_peruntukan = permintaan.get('had_keluaran') or {}
    if diisytiharkan_peruntukan and (
        str(diisytiharkan_peruntukan.get("unit", "")).upper() != str(peruntukan_keluaran.get("unit", "")).upper()
        or diisytiharkan_peruntukan.get('nilai') != peruntukan_keluaran.get('nilai_had_mutlak')
    ):
        penyekat.append({
            'kod': 'DIISYTIHARKAN_KELUARAN_HAD_TIDAK_SEPADAN',
            'diisytiharkan': diisytiharkan_peruntukan,
            'profil': {'nilai': peruntukan_keluaran.get('nilai_had_mutlak'), "unit": peruntukan_keluaran.get("unit")},
        })
    status = 'SEDIA' if not penyekat else 'KONTEKS_MELEBIHI_HAD' if any(butiran_2['kod'] == 'KONTEKS_MELEBIHI_HAD' for butiran_2 in penyekat) else 'DISEKAT'
    pakej = {
        'id_pakej': permintaan.get('id_pakej') or f"CTX-{permintaan.get('id_permintaan', 'BELUM_DIPUTUSKAN')}",
        'versi_skema': '1.5.0',
        'masa_dicipta': waktu_utc_semasa(),
        'id_laluan': id_laluan,
        'tugas': task,
        'id_projek': task.get('id_projek',baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')['id_projek']),
        'id_cabang': task.get('id_cabang','RINTIS' if id_laluan=='LALUAN-RINTIS-PERCUBAAN' else 'UTAMA'),
        'id_snapshot': task.get('id_snapshot') or ('RINTIS' if id_laluan=='LALUAN-RINTIS-PERCUBAAN' else baca_yaml('05_KEADAAN/ASAS_KEADAAN.yaml').get('id_snapshot')),
        'permintaan_sumber': {'laluan_fail':relatif(permintaan_laluan_fail),'sha256':cincangan_sha256_fail(permintaan_laluan_fail)},
        'had_arahan_aksara':reading['had_arahan_aksara'],
        'simpanan_respons_aksara':reading['simpanan_respons_aksara'],
        'profil_model': id_profil_dipilih,
        'dasar_penyedia': deepcopy(permintaan.get('dasar_penyedia', {})),
        'konteks_senarai': {
            'wajib_senarai_sumber': [
                '00_KAWALAN/DAFTAR_LALUAN.yaml',
                *(['00_KAWALAN/INDEKS_PENCETUS.yaml'] if permintaan.get('pencetus') else []),
                *[butiran_2[0] for butiran_2 in senarai_sumber_ke_muat if butiran_2[1] and not laluan_selamat(butiran_2[0]).is_dir()],
                *[butiran_2['laluan_fail'] for butiran_2 in diselesaikan_artifak],
                *([permintaan['segmen_sebelum']['laluan_fail']] if jenis=='SEGMEN_PROSA' and permintaan['segmen']['indeks']>1 else []),
            ],
            'dimuatkan_senarai_sumber': [butiran_2['laluan_fail'] for butiran_2 in rekod_3],
            'tidak_diketahui_senarai_sumber': tidak_diketahui,
            'penyekat': penyekat,
            'ukuran': {
                'aksara': total_aksara,
                'perkataan': total_perkataan,
                'ketat_token_bilangan_tersedia': False,
            },
        },
        'senarai_sumber': rekod_3,
        'peraturan_dilindungi': permintaan.get('peraturan_dilindungi', []) + [
            'Jangan mereka-reka fakta kanon yang belum dimuktamadkan.',
            'Rekodkan cadangan perubahan keadaan secara berasingan daripada prosa.',
            'Patuhi had keluaran dan gunakan unit yang telah ditetapkan.',
            'Patuhi dasar penyedia yang dipilih serta semua kawalan yang ditetapkannya.',
        ],
        'kontrak_keluaran': {
            'jenis_artifak': jenis,
            'peruntukan': peruntukan_keluaran,
            'pembahagian': deepcopy(profil['pembahagian']),
            'segmen': permintaan.get('segmen', {'indeks': 1, 'senarai_id_detik': [], 'segmen_terakhir': False}),
        },
        "status": status,
    }
    # Cap masa binaan adalah metadata audit, bukan masukan semantik.  Tidak termasuk ia
    # memberikan permintaan dan sumber cap jari paket yang sama,
    # yang diperlukan untuk dipercayai sambung_semula/penyimpangan pengesanan.
    pakej['cincangan_skop'] = 'SEMUA_SENARAI_MEDAN_KECUALI_DICIPTA_PADA_DAN_PAKEJ_SHA256'
    dependencies=['00_KAWALAN/PROFIL_BACAAN_TUGAS_V16.yaml','00_KAWALAN/KONTRAK_KELUARAN_V16.yaml','00_KAWALAN/PADANAN_SYARAT_PELAKSANAAN.yaml','00_KAWALAN/KELAS_LALUAN_V16.yaml','00_KAWALAN/DASAR_KONTEKS.yaml','00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml']
    pakej['kebergantungan_pelaksanaan']=[{'laluan_fail':p,'sha256':cincangan_sha256_fail(p)} for p in dependencies]
    from penyusun_arahan import render_arahan
    final_text=render_arahan(pakej)
    while len(final_text)+pakej['simpanan_respons_aksara'] > pakej['had_arahan_aksara']:
        choices=[x for x in rekod_3 if x['keutamaan'] in ('P2_KETONJOLAN','P3_PADA_TUNTUTAN')]
        if not choices:break
        removed=max(choices,key=lambda x:x['aksara']);rekod_3.remove(removed)
        tidak_diketahui.append({'laluan_fail':removed['laluan_fail'],'kod':'DIGUGURKAN_UNTUK_BAJET_ARAHAN_AKHIR'})
        final_text=render_arahan(pakej)
    pakej['konteks_senarai']['dimuatkan_senarai_sumber']=[x['laluan_fail'] for x in rekod_3]
    pakej['konteks_senarai']['ukuran'].update(aksara=sum(x['aksara'] for x in rekod_3),perkataan=sum(x['perkataan'] for x in rekod_3),arahan_akhir_aksara=len(final_text),jumlah_dengan_respons_aksara=len(final_text)+pakej['simpanan_respons_aksara'])
    missing=set(pakej['konteks_senarai']['wajib_senarai_sumber'])-{x['laluan_fail'] for x in rekod_3}
    unused=set(pemilih_2)-dilihat-{x['laluan_fail'] for x in rekod_3}
    if unused:penyekat.append({'kod':'PEMILIH_TIDAK_DIGUNAKAN','fail':sorted(unused),'tindakan':'Aktifkan syarat berkenaan atau keluarkan pemilih yang tidak diperlukan'})
    if missing:penyekat.append({'kod':'SUMBER_WAJIB_TIADA','fail':sorted(missing)})
    if len(final_text)+pakej['simpanan_respons_aksara']>pakej['had_arahan_aksara']:penyekat.append({'kod':'ARAHAN_AKHIR_MELEBIHI_BAJET','aksara':len(final_text)})
    pakej['status']='DISEKAT' if penyekat else 'SEDIA'
    pakej['pakej_sha256']=hash_pakej(pakej)
    return pakej


def utama() -> int:
    penghurai = PenghuraiArahan(description='Bina pakej konteks minimum berserta rekod asal usul bahan')
    penghurai.add_argument('permintaan')
    penghurai.add_argument('--profil')
    penghurai.add_argument('--keluaran', required=True)
    args = penghurai.parse_args()
    try:
        pakej = bina_konteks_pakej(args.permintaan, args.profil)
        tulis_yaml_secara_atom(args.keluaran, pakej, refuse_overwrite=True)
    except KegagalanPelaksanaan as exc:
        print(str(exc))
        return 2
    print(relatif(args.keluaran))
    print(f"Status: {pakej['status']}")
    print(f"Konteks: {pakej['konteks_senarai']['ukuran']['perkataan']} perkataan / {pakej['konteks_senarai']['ukuran']['aksara']} aksara")
    digugurkan = pakej['konteks_senarai'].get('tidak_diketahui_senarai_sumber') or []
    if digugurkan:
        print(f"AMARAN: {len(digugurkan)} sumber tidak dimuatkan:")
        for rekod in digugurkan:
            print(f"- {rekod.get('kod')}: {rekod.get('laluan_fail') or rekod.get('sebab')}")
    if pakej["status"] != 'SEDIA':
        for pemblokir in pakej['konteks_senarai']['penyekat']:
            print(f"- {pemblokir}")
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(utama())
