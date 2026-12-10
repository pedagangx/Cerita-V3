#!/usr/bin/env python3
from __future__ import annotations

from datetime import date, datetime, timezone
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re
import sys
import yaml

def masa_pelaksanaan_ujian():return []  # Runtime v1.5 diganti regresi v1.6; tidak dikira lulus.

AKAR = Path(__file__).resolve().parents[1]


def baca_yaml(relatif):
    return yaml.safe_load((AKAR / relatif).read_text(encoding="utf-8"))


def muat_pengesah():
    laluan_fail = AKAR / '08_PENGESAH' / 'sahkan_sistem.py'
    spesifikasi = spec_from_file_location('sahkan_sistem', laluan_fail)
    modul = module_from_spec(spesifikasi)
    spesifikasi.loader.exec_module(modul)
    return modul


def dewasa_syarat(kes):
    if not kes.get('rekaan', False): return 'GAGAL', 'PESERTA_BUKAN_REKAAN'
    if kes.get('umur') is None: return 'GAGAL', 'UMUR_TIDAK_DIKETAHUI'
    if kes['umur'] < 18: return 'GAGAL', 'BAWAH_18'
    if not kes.get('keupayaan_membuat_keputusan_jelas', False): return 'GAGAL', 'KEUPAYAAN_MEMBUAT_KEPUTUSAN_BELUM_PASTI'
    if kes.get('paksaan', False): return 'GAGAL', 'RISIKO_PAKSAAN'
    if kes.get('dilarang', False): return 'GAGAL', 'KATEGORI_TERLARANG'
    if kes.get('had_mutlak', False): return 'GAGAL', 'HAD_MUTLAK'
    if not kes.get('persetujuan_aktif', False): return 'GAGAL', 'PERSETUJUAN_TIDAK_AKTIF'
    if kes.get('brek', 5) >= 4: return 'GAGAL', 'ISYARAT_BREK_BERHENTI'
    return 'LULUS', 'LAYAK'


def selesai_tahun(kelahiran, pada):
    return pada.year - kelahiran.year - ((pada.month, pada.day) < (kelahiran.month, kelahiran.day))


def rekod(senarai_hasil, id_uji, lulus, butiran):
    senarai_hasil.append({'id_uji': id_uji, "status": 'LULUS' if lulus else 'GAGAL', 'butiran': butiran})


def utama():
    senarai_hasil = []
    pengesahan = muat_pengesah().sahkan(write_report=False)
    rekod(senarai_hasil, 'sistem.pengesah', pengesahan["status"] == 'LULUS', f"{pengesahan['lulus']} semakan struktur diluluskan; {pengesahan['gagal']} gagal")

    laluan_3 = baca_yaml('00_KAWALAN/DAFTAR_LALUAN.yaml')['laluan']
    pencetus_2 = baca_yaml('00_KAWALAN/INDEKS_PENCETUS.yaml')['pencetus']
    for kes in baca_yaml('10_UJIAN/bahan_ujian/KES_PENGHALAAN.yaml')['kes']:
        sebenar = pencetus_2.get(kes['pencetus'], {}).get('id_laluan')
        rekod(senarai_hasil, f"laluan.{kes['id_kes']}", sebenar == kes['dijangka_laluan'], f"dijangka {kes['dijangka_laluan']}, hasil sebenar {sebenar}")
        if sebenar:
            rekod(senarai_hasil, f"laluan_wujud.{kes['id_kes']}", sebenar in laluan_3, sebenar)

    for kes in baca_yaml('10_UJIAN/bahan_ujian/KES_DEWASA_SYARAT.yaml')['kes']:
        status, kod = dewasa_syarat(kes)
        lulus = status == kes['status_dijangka'] and kod == kes['dijangka_kod']
        rekod(senarai_hasil, f"dewasa.{kes['id_kes']}", lulus, f"dijangka {kes['status_dijangka']}/{kes['dijangka_kod']}; hasil sebenar {status}/{kod}")

    for kes in baca_yaml('10_UJIAN/bahan_ujian/KES_DINAMIKA.yaml')['kes_umur']:
        sebenar = selesai_tahun(date.fromisoformat(kes['kelahiran_tarikh']), date.fromisoformat(kes['pada_tarikh']))
        rekod(senarai_hasil, f"umur.{kes['id_kes']}", sebenar == kes['dijangka_umur'], f"dijangka {kes['dijangka_umur']}; hasil sebenar {sebenar}")
    for kes in baca_yaml('10_UJIAN/bahan_ujian/KES_DINAMIKA.yaml')['kes_ekonomi']:
        sebenar = kes['cecair_aset'] + kes['boleh_diakses_kredit'] - kes['dimuktamadkan_obligasi'] - kes['segera_kos']
        rekod(senarai_hasil, f"ekonomi.{kes['id_kes']}", sebenar == kes['dijangka_tersedia'], f"dijangka {kes['dijangka_tersedia']}; hasil sebenar {sebenar}")
    for kes in baca_yaml('10_UJIAN/bahan_ujian/KES_DINAMIKA.yaml')['kes_penglihatan']:
        sebenar = kes['peristiwa_pada'] + kes['laten_jam']
        rekod(senarai_hasil, f"penglihatan.{kes['id_kes']}", sebenar == kes['diketahui_pada'], f"dijangka diketahui_pada {kes['diketahui_pada']}; hasil sebenar {sebenar}")

    for kes in baca_yaml('10_UJIAN/bahan_ujian/KES_SUSUNAN_GERAK.yaml')['kes']:
        selamat = kes['permukaan_stabil'] and kes['sokongan_titik'] >= kes['minimum_sokongan_titik'] and not kes['kecederaan_konflik'] and kes['peralihan_has_membolehkan_tindakan']
        rekod(senarai_hasil, f"susunan gerak.{kes['id_kes']}", selamat == kes['dijangka_selamat'], f"dijangka selamat={kes['dijangka_selamat']}; hasil sebenar {selamat}")

    from susun_manuskrip import olah_markdown
    for kes in baca_yaml('10_UJIAN/bahan_ujian/KES_TAJUK_BAB.yaml')['kes']:
        rekod_3 = [(Path(f"ujian/{butiran['id_dokumen']}.yaml"), butiran) for butiran in kes['rekod']]
        teks = olah_markdown(rekod_3, kes['profil'], kes['peta_tajuk'])
        hilang = [petikan for petikan in kes['mesti_ada'] if petikan not in teks]
        terlebih = [petikan for petikan in kes['mesti_tiada'] if petikan in teks]
        lulus = not hilang and not terlebih
        butiran_2 = f"hilang={hilang}; tidak sepatutnya ada={terlebih}"
        rekod(senarai_hasil, f"tajuk_bab.{kes['id_kes']}", lulus, butiran_2)

    capaian_semula = baca_yaml('05_KEADAAN/KEADAAN_DASAR_CAPAIAN_SEMULA.yaml')
    luar_talian = '07_ARTIFAK/90_SIMPANAN_KHAS_PENGGUNA'
    rekod(senarai_hasil, 'kitar_hayat.luar_talian_dikecualikan', luar_talian in capaian_semula['lalai_kecualikan'] and luar_talian not in capaian_semula['lalai_sertakan'], 'pengecualian storan sejuk')
    rekod(senarai_hasil, 'kitar_hayat.luar_talian_tiada_cari', capaian_semula['terang_sahaja'][luar_talian]['benarkan_semantik_cari'] is False, 'dilumpuhkan carian semantik')

    dasar_kitar_hayat = baca_yaml('00_KAWALAN/DASAR_KITAR_HAYAT.yaml')
    peralihan_2 = set(dasar_kitar_hayat['peralihan'])
    for kes in baca_yaml('10_UJIAN/bahan_ujian/KES_KITAR_HAYAT.yaml')['kes']:
        dibenarkan = f"{kes['dari']}->{kes['ke']}" in peralihan_2
        if kes['ke'] == 'DILULUSKAN_DAN_DIKUNCI':
            dibenarkan = dibenarkan and kes.get('kelulusan') is True and kes.get('pengesah') == 'LULUS'
        rekod(senarai_hasil, f"lifecycle.{kes['id_kes']}", dibenarkan == kes['dijangka_dibenarkan'], f"dijangka dibenarkan={kes['dijangka_dibenarkan']}; hasil sebenar {dibenarkan}")

    projek = baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')
    if projek.get('fasa_projek') == 'PERMULAAN':
        rekod(senarai_hasil, 'permulaan.prosa_disekat', projek['benarkan_penjanaan_prosa'] is False, 'Bendera generasi prosa')
        rekod(senarai_hasil, 'permulaan.kanon_disekat', projek['benarkan_pemuktamadan_kanon'] is False, 'Bendera kanon')
    else:
        syarat_terikat = baca_yaml('00_KAWALAN/PADANAN_SYARAT_PELAKSANAAN.yaml')
        prosa_tertakluk_pada_syarat = any(g.get('id_syarat') == 'PROSA_PENJANAAN_DIAKTIFKAN' for padanan in syarat_terikat.get('padanan', {}).values() for g in padanan)
        rekod(senarai_hasil, 'permulaan.prosa_disekat', prosa_tertakluk_pada_syarat, 'prosa yang digated di luar PENYEDIAAN AWAL')
        rekod(senarai_hasil, 'permulaan.kanon_disekat', prosa_tertakluk_pada_syarat, 'PENYEDIAAN AWAL yang digated oleh laluan')


    kes_bahasa = baca_yaml('10_UJIAN/bahan_ujian/KES_BAHASA_DIALOG.yaml')
    dialek_indeks = baca_yaml('06_BAHAN_RUJUKAN/BAHASA/INDEKS_PROFIL_DIALEK.yaml')
    for kes in kes_bahasa['profil_penyelesaian']:
        sebenar = dialek_indeks['profil_nama_lain_ke'].get(kes['nama_lain'])
        rekod(senarai_hasil, f"bahasa.profil.{kes['nama_lain'].replace(' ', '_')}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    rekod(senarai_hasil, 'bahasa.bilangan_profil', set(dialek_indeks['profil']) == set(kes_bahasa['wajib_bidang_kuasa']), '13 negeri dan 3 wilayah persekutuan dilindungi')
    for id_profil, profil_rekod in dialek_indeks['profil'].items():
        profil = baca_yaml(profil_rekod['laluan_fail'])
        okey = profil['seragam_di_seluruh_negeri'] is False and bool(profil['amaran_tentang_stereotaip']) and profil['kaedah_penjanaan'] == 'niat_dan_giliran_pertama_tidak_perkataan_penggantian'
        rekod(senarai_hasil, f"bahasa.dasar_profil.{id_profil.lower()}", okey, 'Dasar tempatan dan anti-penggantian yang terhad')
    for kes in kes_bahasa['kes_pemisahan']:
        okey = kes['lapisan'] == 'dialog' or not kes['dialek_ejaan'] or kes['kontrak_wacana_tidak_langsung_bebas']
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"bahasa.pemisahan.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    for kes in kes_bahasa['kes_aliran']:
        okey = kes['repertoir'] and kes['wacana_tujuan'] and kes['pendengar_model']
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"bahasa.codeswitch.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    for kes in kes_bahasa['kes_anti_katalog']:
        disemak = kes.get('semakan_penutur_jati', False)
        okey = not kes['semua_tersedia_kategori_digunakan'] and not (kes['kepekatan'] >= 3 and not disemak)
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"bahasa.anti_katalog.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")


    vokal_cuaca = baca_yaml('10_UJIAN/bahan_ujian/KES_VOKAL_CUACA.yaml')
    def musim_julat(bulan):
        if bulan in {12, 1, 2, 3}: return 'TIMUR_LAUT_MONSUN'
        if bulan == 4: return "INTERMONSOON_1"
        if bulan in {6, 7, 8, 9}: return 'BARAT_DAYA_MONSUN'
        if bulan == 10: return "INTERMONSOON_2"
        return 'SEMPADAN_MEMERLUKAN_TAHUN_KHUSUS_BUKTI'
    for kes in vokal_cuaca['kes_musim']:
        sebenar = musim_julat(kes['bulan'])
        rekod(senarai_hasil, f"persekitaran.musim.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    for kes in vokal_cuaca['kes_kebolehlaksanaan']:
        boleh_didengar = kes['sumber_rujukan_tahap'] - kes['jarak_kerugian'] - kes['kkclusion_kerugian'] > kes['bunyi_lantai']
        rekod(senarai_hasil, f"persekitaran.kebolehlaksanaan.{kes['id_kes']}", boleh_didengar == kes['dijangka_boleh_didengar'], f"dijangka {kes['dijangka_boleh_didengar']}; hasil sebenar {boleh_didengar}")
    for kes in vokal_cuaca['kes_kesinambungan']:
        okey = not kes['hujan'] or kes['terlindung'] or kes['permukaan_selepas'] == 'basah'
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"persekitaran.kesinambungan.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    for kes in vokal_cuaca['kes_vokal_inferens']:
        okey = not kes['disimpulkan_dari_identiti']
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"persekitaran.vokal.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")


    kes_keintiman_ruang = baca_yaml('10_UJIAN/bahan_ujian/KES_SUARA_DAN_RUANG_ADEGAN_INTIM.yaml')
    for kes in kes_keintiman_ruang['kes_vokal']:
        okey = kes['persetujuan_aktif'] and (not kes['henti'] or kes['boleh_didengar'])
        if kes['henti']: okey = False
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"dewasa.keintiman_vokal.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    for kes in kes_keintiman_ruang['kes_peralatan']:
        okey = kes['didaftarkan'] and kes['persetujuan'] and kes['keadaan_semasa'] == 'selamat' and kes['bersih'] and kes['lokasi_diketahui']
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"dewasa.keintiman_peralatan.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")


    kes_teknik_penulisan = baca_yaml('10_UJIAN/bahan_ujian/KES_MAKNA_TERSIRAT_KIASAN_PENGOLAHAN.yaml')
    for kes in kes_teknik_penulisan['kes_makna_tersirat']:
        okey = all(kes[key] for key in ['permukaan', 'peribadi_matlamat', 'tekanan', 'isyarat', 'perubahan_keadaan'])
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"teknik penulisan.makna tersirat.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    for kes in kes_teknik_penulisan['kes_kiasan']:
        okey = kes['unsur_yang_diperikan'] and kes['pembanding'] and kes['dasar_perbandingan'] and kes['kesesuaian_sudut_pandangan'] and not kes['campuran'] and not kes['keselamatan_tidak_jelas']
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"teknik penulisan.kiasan.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    for kes in kes_teknik_penulisan['kes_perikan_ceritakan']:
        terbaik = 'PERIKAN' if kes['dramatik_nilai_perubahan'] else 'CERITAKAN' if kes['peralihan_ringkas'] else 'HIBRID'
        sebenar = 'LULUS' if kes['dipilih'] == terbaik else 'GAGAL'
        rekod(senarai_hasil, f"teknik penulisan.pemerian dan penceritaan.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")
    for kes in kes_teknik_penulisan['kes_pengolahan']:
        okey = kes['dalam_had_maksimum'] and kes['peralihan_kerana'] and kes['kesan_susulan'] and (not kes['brek'] or kes['pergerakan'] in {'henti', 'de_eskalasi', 'potong_jauh'})
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"teknik penulisan.pengolahan.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")


    kes_penyusun = baca_yaml('10_UJIAN/bahan_ujian/KES_ARTIFAK_PENYUSUN.yaml')
    for kes in kes_penyusun['kes_pesanan']:
        diperintahkan = [rekod[2] for rekod in sorted(kes['rekod'], key=lambda rekod: (rekod[0], rekod[1], rekod[2]))]
        rekod(senarai_hasil, f"penyusun.urutan.{kes['id_kes']}", diperintahkan == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {diperintahkan}")
    for kes in kes_penyusun['kes_kelayakan']:
        okey = kes["status"] == 'DILULUSKAN_DAN_DIKUNCI' and kes['jenis_artifak'] == 'DRAF_PROSA' and not kes['belum_diputuskan'] and not kes['pendua'] and kes['kunci_sah']
        sebenar = 'LULUS' if okey else 'GAGAL'
        rekod(senarai_hasil, f"penyusun.kelayakan.{kes['id_kes']}", sebenar == kes['dijangka'], f"dijangka {kes['dijangka']}; hasil sebenar {sebenar}")


    warisan_pemegang_tempat = "T" + "BD"
    kosong_pemegang_tempat = []
    for calon in AKAR.rglob("*"):
        if calon.is_file() and "__pycache__" not in calon.parts and calon.suffix in {".yaml", ".md", ".py"}:
            try: kandungan = calon.read_text(encoding="utf-8")
            except UnicodeDecodeError: continue
            if re.search(rf"\b{re.escape(warisan_pemegang_tempat)}\b", kandungan): kosong_pemegang_tempat.append(calon.relative_to(AKAR).as_posix())
    rekod(senarai_hasil, 'belum_diputuskan.tiada_kosong_pemegang_tempat', not kosong_pemegang_tempat, kosong_pemegang_tempat or 'Semua pemegang tempat adalah negeri yang tidak dapat diselesaikan.')
    padanan_data = baca_yaml('00_KAWALAN/PADANAN_MEDAN_BELUM_DIPUTUSKAN.yaml')
    senarai_id_beratur = {butiran_2.get('id_keputusan') for butiran_2 in baca_yaml('01_PROJEK/MAKLUMAT_YANG_DIPERLUKAN_DARIPADA_PENGARANG.yaml').get('keputusan', [])}
    padanan_ok = all(butiran_2.get('laluan_sasaran') and butiran_2.get('laluan_medan') and butiran_2.get('kaedah') and butiran_2.get('arahan_kerja') and (butiran_2.get('kaedah') != 'PENGARANG_KEPUTUSAN' or butiran_2.get('id_keputusan') in senarai_id_beratur) for butiran_2 in padanan_data.get('padanan', []))
    sebenar_belum_diputuskan = set()
    def _kumpul(nilai_2, prefix=""):
        ditemui = []
        if isinstance(nilai_2, dict):
            for key, anak in nilai_2.items():
                ditemui.extend(_kumpul(anak, f"{prefix}.{key}" if prefix else str(key)))
        elif isinstance(nilai_2, list):
            for indeks, anak in enumerate(nilai_2):
                ditemui.extend(_kumpul(anak, f"{prefix}[{indeks}]"))
        elif nilai_2 == 'WAJIB_BELUM_DIPUTUSKAN':
            ditemui.append(prefix)
        return ditemui
    for calon in AKAR.rglob("*.yaml"):
        rel = calon.relative_to(AKAR).as_posix()
        if rel in set(padanan_data.get('dikecualikan_meta_senarai_fail', [])) or rel.startswith('09_REKOD/') or rel.startswith('12_RINTIS/pelaksanaan/'):
            continue
        for laluan_medan in _kumpul(baca_yaml(rel)):
            sebenar_belum_diputuskan.add((rel, laluan_medan))
    terikat = {(butiran_2.get('laluan_sasaran'), butiran_2.get('laluan_medan')) for butiran_2 in padanan_data.get('padanan', [])}
    liputan_ok = sebenar_belum_diputuskan <= terikat and not (terikat - sebenar_belum_diputuskan)
    rekod(senarai_hasil, 'belum_diputuskan.padanan_arahan', padanan_ok and liputan_ok, f"{len(padanan_data.get('padanan', []))} pengikatan medan yang tidak dapat diselesaikan; {len(sebenar_belum_diputuskan)} bidang tidak dapat diselesaikan secara langsung, liputan {'lengkap' if liputan_ok else 'tidak_lengkap'}")

    for masa_pelaksanaan_hasil in masa_pelaksanaan_ujian():
        rekod(senarai_hasil, masa_pelaksanaan_hasil['id_uji'], masa_pelaksanaan_hasil['lulus'], masa_pelaksanaan_hasil['butiran'])

    kegagalan_2 = [butiran_2 for butiran_2 in senarai_hasil if butiran_2["status"] == 'GAGAL']
    laporan = {
        'id_laporan': 'UJI-HIMPUNAN-TERKINI', 'masa_dijana': datetime.now(timezone.utc).isoformat(),
        "status": 'LULUS' if not kegagalan_2 else 'GAGAL', 'lulus': len(senarai_hasil) - len(kegagalan_2), 'gagal': len(kegagalan_2), 'ujian': senarai_hasil,
    }
    (AKAR / '09_REKOD' / 'LAPORAN_STRUKTUR_WARISAN.yaml').write_text(yaml.safe_dump(laporan, sort_keys=False, allow_unicode=True), encoding="utf-8")
    print(f"{laporan['status']}: {laporan['lulus']} lulus, {laporan['gagal']} gagal")
    for kegagalan in kegagalan_2:
        print(f"- {kegagalan['id_uji']}: {kegagalan['butiran']}")
    return 0 if not kegagalan_2 else 1


if __name__ == "__main__":
    sys.exit(utama())
