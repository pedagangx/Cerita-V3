#!/usr/bin/env python3
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import re
import json
import sys
import yaml

AKAR = Path(__file__).resolve().parents[1]

AWALAN_PELAKSANAAN = (
    '07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/',
    '07_ARTIFAK/10_DALAM_SEMAKAN/',
    '07_ARTIFAK/20_DILULUSKAN_DAN_DIKUNCI/',
    '07_ARTIFAK/30_DIGANTI_ATAU_DITAMATKAN/',
    '07_ARTIFAK/90_SIMPANAN_KHAS_PENGGUNA/',
    '09_REKOD/LAPORAN_PELAKSANAAN/',
    '12_RINTIS/pelaksanaan/',
)


def ialah_masa_pelaksanaan_dijana(laluan_fail: str) -> bool:
    return not laluan_fail.endswith('/BACA_DAHULU.md') and laluan_fail.startswith(AWALAN_PELAKSANAAN)


def baca_yaml(relatif):
    with (AKAR / relatif).open("r", encoding="utf-8") as tangan:
        return yaml.safe_load(tangan)


def semua_senarai_fail():
    ditemui = set()
    for laluan_fail in AKAR.rglob("*"):
        if not laluan_fail.is_file() or "__pycache__" in laluan_fail.parts or laluan_fail.suffix == ".pyc":
            continue
        relatif_laluan_fail = laluan_fail.relative_to(AKAR).as_posix()
        if relatif_laluan_fail.startswith('09_REKOD/TRANSAKSI_V16/'):
            continue
        if not ialah_masa_pelaksanaan_dijana(relatif_laluan_fail):
            ditemui.add(relatif_laluan_fail)
    return ditemui


def masa_pelaksanaan_senarai_fail():
    ditemui = []
    for laluan_fail in AKAR.rglob("*"):
        if not laluan_fail.is_file() or "__pycache__" in laluan_fail.parts or laluan_fail.suffix == ".pyc":
            continue
        relatif_laluan_fail = laluan_fail.relative_to(AKAR).as_posix()
        if ialah_masa_pelaksanaan_dijana(relatif_laluan_fail):
            ditemui.append(relatif_laluan_fail)
    return sorted(ditemui)


def tambah(senarai_hasil, id_uji, lulus, butiran, tahap_keseriusan='GAGAL'):
    senarai_hasil.append({'id_uji': id_uji, "status": 'LULUS' if lulus else tahap_keseriusan, 'butiran': butiran})


KELUARGA_AYIE = {
    '02_KANON/PANDUAN_WATAK/WATAK-001_NAZRI.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-002_SAODAH.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-004_ROZITA.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-005_HABIBAH.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-003_HALIMAH.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-006_NAIMAH.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-032_MEGAT.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-024_NAJMUDDIN.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-025_NAJMI.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-033_FARIDAH.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-023_HASHIMAH.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-038_AISYAH.yaml',
    '02_KANON/PANDUAN_WATAK/WATAK-040_BALQIS.yaml',
    # Wahida: Ayie hanya selepas nikah November 1996 (A26)
    '02_KANON/PANDUAN_WATAK/WATAK-007_WAHIDA.yaml',
}


def sahkan(write_report=True):
    senarai_hasil = []
    yaml_ralat = []
    for laluan_fail in sorted(AKAR.rglob("*.yaml")):
        try:
            with laluan_fail.open("r", encoding="utf-8") as tangan:
                yaml.safe_load(tangan)
        except Exception as exc:
            yaml_ralat.append(f"{laluan_fail.relative_to(AKAR)}: {exc}")
    tambah(senarai_hasil, 'yaml.penguraian', not yaml_ralat, yaml_ralat or 'semua fail YAML')

    daftar = baca_yaml('00_KAWALAN/DAFTAR_FAIL.yaml')
    didaftarkan = {butiran_2['laluan_fail'] for butiran_2 in daftar.get('senarai_fail', [])}
    sebenar = semua_senarai_fail()
    tambah(senarai_hasil, 'daftar.tiada_senarai_fail', not (didaftarkan - sebenar), sorted(didaftarkan - sebenar) or 'semua fail yang didaftarkan')
    tambah(senarai_hasil, 'daftar.anak_yatim', not (sebenar - didaftarkan), sorted(sebenar - didaftarkan) or 'semua fail didaftarkan')
    tiada_pengguna_fail = sorted(butiran_2['laluan_fail'] for butiran_2 in daftar.get('senarai_fail', []) if not butiran_2.get('dirujuk_oleh'))
    tambah(senarai_hasil, 'daftar.pengguna_fail', not tiada_pengguna_fail, tiada_pengguna_fail or 'Setiap fail mempunyai sekurang-kurangnya satu pengguna.')

    masa_pelaksanaan_ralat = []
    for relatif_laluan_fail in masa_pelaksanaan_senarai_fail():
        laluan_fail = AKAR / relatif_laluan_fail
        if laluan_fail.stat().st_size == 0:
            masa_pelaksanaan_ralat.append(f"{relatif_laluan_fail}:fail masa larian kosong")
            continue
        if relatif_laluan_fail.startswith('09_REKOD/LAPORAN_PELAKSANAAN/'):
            if laluan_fail.suffix.lower() not in {".yaml", ".yml", ".json"}:
                masa_pelaksanaan_ralat.append(f"{relatif_laluan_fail}Laporan masa larian mesti YAML")
                continue
            rekod = (json.loads(laluan_fail.read_text(encoding="utf-8")) if laluan_fail.suffix.lower() == '.json' else yaml.safe_load(laluan_fail.read_text(encoding="utf-8"))) or {}
            v16_scope=isinstance(rekod,dict) and set(rekod)=={'tindakan','skop'} and isinstance(rekod['skop'],dict)
            v16_approval=isinstance(rekod,dict) and set(rekod)=={'muatan','id_kunci','tandatangan'} and isinstance(rekod['muatan'],dict)
            v16_request=isinstance(rekod,dict) and laluan_fail.suffix.lower() in {'.yaml','.yml'} and 'id_permintaan' in rekod and 'tugas' in rekod
            v16_spec=isinstance(rekod,dict) and laluan_fail.suffix.lower() in {'.yaml','.yml'} and 'id_urus_niaga' in rekod and 'perubahan_keadaan' in rekod
            if laluan_fail.suffix.lower()=='.json' and not (laluan_fail.name.startswith('kelulusan_') and v16_approval):
                masa_pelaksanaan_ralat.append(f"{relatif_laluan_fail}: JSON bukan resit kelulusan")
            elif not v16_scope and not v16_approval and not v16_request and not v16_spec and (not isinstance(rekod, dict) or not (rekod.get('id_laporan') or rekod.get('id_audit')) or not rekod.get("status")):
                masa_pelaksanaan_ralat.append(f"{relatif_laluan_fail}: laporan identiti/status tiada")
        elif relatif_laluan_fail.startswith('07_ARTIFAK/') and laluan_fail.suffix.lower() in {".yaml", ".yml"}:
            rekod = yaml.safe_load(laluan_fail.read_text(encoding="utf-8")) or {}
            sah_identiti = any(rekod.get(key) for key in ['id_dokumen', 'id_pakej', 'id_laporan', 'id_audit', 'id_kunci'])
            if not isinstance(rekod, dict) or not sah_identiti:
                masa_pelaksanaan_ralat.append(f"{relatif_laluan_fail}: identiti masa pelaksanaan hilang")
            if relatif_laluan_fail.startswith('07_ARTIFAK/20_DILULUSKAN_DAN_DIKUNCI/') and not (
                rekod.get("status") == 'DILULUSKAN_DAN_DIKUNCI' or rekod.get('id_kunci')
            ):
                masa_pelaksanaan_ralat.append(f"{relatif_laluan_fail}: dikunci-zon status/kunci identiti tidak sah")
    tambah(senarai_hasil, 'masa_pelaksanaan.senarai_keluaran_ditadbir', not masa_pelaksanaan_ralat, masa_pelaksanaan_ralat or f"semua {len(masa_pelaksanaan_senarai_fail())} keluaran masa larian kitar_hayat/jalankan ditadbir")

    senarai_2 = baca_yaml('00_KAWALAN/DAFTAR_LALUAN.yaml')
    laluan_3 = senarai_2.get('laluan', {})
    versi_pakej = (AKAR / 'VERSI').read_text(encoding="utf-8").strip()
    versi_pencetus = baca_yaml('00_KAWALAN/INDEKS_PENCETUS.yaml').get('versi')
    versi_ok = senarai_2.get('versi') == versi_pakej and versi_pencetus == versi_pakej
    tambah(senarai_hasil, 'masa_pelaksanaan.kawalan_versi', versi_ok, {'pakej': versi_pakej, 'penghalaan': senarai_2.get('versi'), 'pencetus': versi_pencetus} if not versi_ok else versi_pakej)
    rosak = []
    luar_talian_bocor = []
    for id_laluan, laluan_2 in laluan_3.items():
        rujukan = [laluan_2.get('enjin')] + laluan_2.get('urutan_bacaan_wajib', []) + [x.get('laluan_fail') for x in laluan_2.get('masukan_bersyarat', [])] + laluan_2.get('pengesah', [])
        for ruj in [r for r in rujukan if r]:
            if not (AKAR / ruj).exists():
                rosak.append(f"{id_laluan}: {ruj}")
            if ruj.startswith('07_ARTIFAK/90_SIMPANAN_KHAS_PENGGUNA') and id_laluan != 'LALUAN-ARKIB-BUKA':
                luar_talian_bocor.append(f"{id_laluan}: {ruj}")
        zon = laluan_2.get('zon_keluaran')
        if zon and zon != 'keluaran_piawai' and not (AKAR / zon).exists():
            rosak.append(f"{id_laluan} keluaran: {zon}")
    tambah(senarai_hasil, 'laluan.laluan', not rosak, rosak or 'Semua sasaran laluan wujud')
    tambah(senarai_hasil, 'laluan.luar_talian_simpanan_pengasingan', not luar_talian_bocor, luar_talian_bocor or 'storan sejuk bukanlah masukan laluan lalai')

    pencetus_2 = baca_yaml('00_KAWALAN/INDEKS_PENCETUS.yaml').get('pencetus', {})
    belum_diputuskan = sorted(f"{pencetus}->{rekod.get('id_laluan')}" for pencetus, rekod in pencetus_2.items() if rekod.get('id_laluan') not in laluan_3)
    tambah(senarai_hasil, 'pencetus.azam', not belum_diputuskan, belum_diputuskan or 'semua pemicu diselesaikan')

    antara_muka = baca_yaml('04_ENJIN/SKEMA_ANTARA_MUKA_ENJIN.yaml')
    wajib_senarai_medan = set(antara_muka.get('wajib_senarai_medan', []))
    enjin_ralat = []
    for laluan_fail in sorted((AKAR / '04_ENJIN').glob("*.yaml")):
        if laluan_fail.name == 'SKEMA_ANTARA_MUKA_ENJIN.yaml':
            continue
        data = yaml.safe_load(laluan_fail.read_text(encoding="utf-8")) or {}
        tiada = wajib_senarai_medan - set(data)
        if tiada:
            enjin_ralat.append(f"{laluan_fail.name}: {sorted(tiada)}")
        for medan in ['senarai_masukan', 'rujukan', 'syarat_wajib', 'proses', 'senarai_keluaran', 'menghasilkan', 'pengesah']:
            if not isinstance(data.get(medan), list):
                enjin_ralat.append(f"{laluan_fail.name}: {medan} mesti senarai")
        if laluan_fail.name.startswith('DEWASA_') and data.get('tugas_kelas') != 'dewasa':
            enjin_ralat.append(f"{laluan_fail.name}: tugas_kelas mesti dewasa")
        for ruj in data.get('senarai_masukan', []) + data.get('rujukan', []) + data.get('pengesah', []):
            if not (AKAR / ruj).exists():
                enjin_ralat.append(f"{laluan_fail.name}: tiada {ruj}")
    tambah(senarai_hasil, 'enjin.antara_muka', not enjin_ralat, enjin_ralat or 'semua enjin memenuhi antara muka')

    formula_data = baca_yaml('00_KAWALAN/DAFTAR_FORMULA.yaml')
    bad_berat = []
    for id_formula, formula in formula_data.get('formula', {}).items():
        berat = formula.get('berat', {})
        if abs(sum(berat.values()) - 1.0) > 1e-9:
            bad_berat.append(f"{id_formula}={sum(berat.values())}")
    tambah(senarai_hasil, 'formula.berat', not bad_berat, bad_berat or 'semua berat formula 1.0')

    rujukan_senarai_fail = {p.relative_to(AKAR).as_posix() for p in (AKAR / '06_BAHAN_RUJUKAN').rglob("*") if p.is_file()}
    penggunaan = baca_yaml('00_KAWALAN/LEJAR_PENGGUNAAN_RUJUKAN.yaml')
    penggunaan_laluan = {butiran_2['laluan_fail'] for butiran_2 in penggunaan.get('rujukan', [])}
    tambah(senarai_hasil, 'rujukan.penggunaan', rujukan_senarai_fail == penggunaan_laluan, {'tiada': sorted(rujukan_senarai_fail - penggunaan_laluan), 'tambahan': sorted(penggunaan_laluan - rujukan_senarai_fail)} if rujukan_senarai_fail != penggunaan_laluan else 'setiap rujukan mempunyai penggunaan')
    tidak_digunakan_rujukan = [butiran_2['laluan_fail'] for butiran_2 in penggunaan.get('rujukan', []) if not butiran_2.get('memakan_enjin') and not butiran_2.get('laluan')]
    tambah(senarai_hasil, 'rujukan.tiada_tanpa_rujukan', not tidak_digunakan_rujukan, tidak_digunakan_rujukan or 'setiap rujukan digunakan')

    # Laluan yang didakwa oleh lejar mesti BENAR-BENAR merujuk fail itu (dalam enjin,
    # urutan_bacaan_wajib, masukan_bersyarat, atau pengesah) — bukan sekadar medan
    # 'laluan' yang diisi. Tanpa semakan ini, fail kraf boleh didakwa digunakan
    # sedangkan tiada laluan pernah memuatkannya.
    daftar_laluan = baca_yaml('00_KAWALAN/DAFTAR_LALUAN.yaml').get('laluan', {})

    def laluan_merujuk(id_laluan, laluan_fail):
        butiran_3 = daftar_laluan.get(id_laluan) or {}
        rujukan_2 = [butiran_3.get('enjin')] + list(butiran_3.get('urutan_bacaan_wajib') or []) + [x.get('laluan_fail') for x in (butiran_3.get('masukan_bersyarat') or [])] + list(butiran_3.get('pengesah') or [])
        for rujukan_3 in rujukan_2:
            if not rujukan_3:
                continue
            if rujukan_3 == laluan_fail or laluan_fail.startswith(rujukan_3.rstrip('/') + '/'):
                return True
        return False

    rujukan_tak_dimuat = [f"{butiran_2['laluan_fail']} -> {id_laluan}" for butiran_2 in penggunaan.get('rujukan', []) for id_laluan in (butiran_2.get('laluan') or []) if id_laluan in daftar_laluan and not laluan_merujuk(id_laluan, butiran_2['laluan_fail'])]
    tambah(senarai_hasil, 'rujukan.laluan_benar_benar_memuat', not rujukan_tak_dimuat, rujukan_tak_dimuat[:10] or 'setiap laluan yang didakwa benar-benar merujuk failnya')

    # Semakan di atas hanya mengesahkan RUJUKAN wujud; ia tidak mengesahkan sumber itu
    # benar-benar BOLEH DIMUAT. Akibatnya laluan boleh mati sepenuhnya — DISEKAT pada
    # setiap permintaan — tanpa dikesan: sumber utamanya melebihi had pemilihan dan
    # tiada `pemilih_lalai` atau `had_pemilihan_aksara` untuknya. Enam laluan pernah
    # berada dalam keadaan ini serentak. Semakan ini membina semula keputusan pemilihan
    # sebenar bagi setiap sumber yang diisytihar oleh setiap laluan.
    had_dasar = baca_yaml('00_KAWALAN/DASAR_KONTEKS.yaml').get('had', {})
    if str(AKAR / '11_ALAT') not in sys.path:
        sys.path.insert(0, str(AKAR / '11_ALAT'))
    import pembina_pakej_konteks as _pembina

    sumber_tak_boleh_dimuat = []
    for id_laluan_2, butiran_4 in daftar_laluan.items():
        had_laluan = dict(had_dasar)
        if butiran_4.get('had_pemilihan_aksara'):
            had_laluan['maksimum_dipilih_rujukan_aksara'] = int(butiran_4['had_pemilihan_aksara'])
            had_laluan['maksimum_tidak_dipilih_markdown_aksara'] = int(butiran_4['had_pemilihan_aksara'])
        if butiran_4.get('had_mutlak_pakej_aksara'):
            had_laluan['mutlak_pakej_aksara'] = int(butiran_4['had_mutlak_pakej_aksara'])
        pemilih_lalai_2 = butiran_4.get('pemilih_lalai') or {}
        diisytihar = [butiran_4.get('enjin')]
        diisytihar += list(butiran_4.get('urutan_bacaan_wajib') or [])
        diisytihar += [x.get('laluan_fail') for x in (butiran_4.get('masukan_bersyarat') or [])]
        for rujukan_4 in diisytihar:
            if not rujukan_4:
                continue
            fail_2 = AKAR / rujukan_4
            if not fail_2.is_file():
                continue
            try:
                _pembina.pilih_kandungan(fail_2, pemilih_lalai_2.get(rujukan_4) or {}, had_laluan, True)
            except _pembina.KegagalanPelaksanaan as ralat_2:
                sumber_tak_boleh_dimuat.append(f'{id_laluan_2}: {rujukan_4} ({ralat_2})')
            except Exception as ralat_3:  # noqa: BLE001
                sumber_tak_boleh_dimuat.append(f'{id_laluan_2}: {rujukan_4} ({type(ralat_3).__name__}: {ralat_3})')
    tambah(
        senarai_hasil,
        'rujukan.setiap_sumber_laluan_boleh_dimuat',
        not sumber_tak_boleh_dimuat,
        sumber_tak_boleh_dimuat[:10] or 'setiap sumber yang diisytihar oleh laluan boleh dimuat',
    )

    # Perihalan tubuh tidak boleh mengandungi angka atau huruf cawan. Ukuran berangka
    # dilarang dalam prosa (SENARAI-KATA.md, contoh-kesilapan.md), jadi angka dalam kanun
    # hanya boleh berfungsi sebagai nota dalaman — dan dalam praktiknya ia bocor ke fail
    # panduan lalu dipakai semula oleh model. Sebelum ini kanun memegang dua sistem nombor
    # yang saling bercanggah (fail watak vs panduan pakaian) dan beberapa nilai yang tidak
    # munasabah bagi wanita Melayu kampung (band 36-38 pada rangka 150-155 cm).
    medan_perihalan = (('stabil_rupa', 'buah_dada'), ('fizikal_intim', 'buah_dada'), ('fizikal_intim', 'zakar'))
    perihalan_berangka = []
    for fail_3 in sorted((AKAR / '02_KANON/PANDUAN_WATAK').glob('WATAK-*.yaml')):
        butiran_5 = (yaml.safe_load(fail_3.read_text(encoding='utf-8')) or {}).get('watak') or {}
        for induk_2, medan_2 in medan_perihalan:
            nilai_3 = (butiran_5.get(induk_2) or {}).get(medan_2)
            if nilai_3 and re.search(r'\d', str(nilai_3)):
                perihalan_berangka.append(f'{fail_3.name}: {induk_2}.{medan_2} = {str(nilai_3)[:60]}')
    tambah(
        senarai_hasil,
        'kanon.perihalan_tubuh_tiada_angka',
        not perihalan_berangka,
        perihalan_berangka[:10] or 'perihalan tubuh bebas angka — saiz, bentuk dan puting diterangkan, bukan diukur',
    )

    # Seksyen yatim. Semakan 'rujukan.setiap_sumber_laluan_boleh_dimuat' hanya membuktikan
    # sumber BOLEH dimuat — bukan bahawa isinya benar-benar sampai ke meja penulis. Sebuah
    # fail boleh diisytihar sebagai sumber oleh sesuatu laluan, tetapi pemilih
    # 'tajuk_markdown' hanya mengambil sebahagian kecil daripadanya; selebihnya menjadi
    # berat mati yang tidak pernah dibaca oleh mana-mana laluan. Contoh sebenar:
    # panduan-deria-ruang.md 73,664 aksara / 21 seksyen, tetapi tiga laluan yang memuatnya
    # semuanya memilih tiga seksyen yang sama — 9.9% sahaja. Semakan ini melaporkan seksyen
    # yang wujud dalam fail sumber ber-pemilih tetapi tidak dipilih oleh MANA-MANA laluan.
    # Tahap AMARAN: ia inventori untuk keputusan pengarang (sambung atau buang), bukan
    # kecacatan yang menghalang penjanaan. Naikkan ke GAGAL setelah keputusan dibuat.
    # Sebuah seksyen hanya yatim jika TIADA laluan mencapainya — sama ada dengan memilihnya
    # melalui 'tajuk_markdown', atau dengan memuatkan fail itu penuh (sumber disenaraikan
    # tanpa pemilih tajuk). Fail yang dimuat penuh oleh sekurang-kurangnya satu laluan
    # dikecualikan sepenuhnya, kerana setiap seksyennya sudah sampai ke meja penulis.
    dipilih_mengikut_fail: dict[str, set[str]] = {}
    dimuat_penuh: set[str] = set()
    for butiran_6 in daftar_laluan.values():
        sumber_2 = [butiran_6.get('enjin')]
        sumber_2 += list(butiran_6.get('urutan_bacaan_wajib') or [])
        sumber_2 += list(butiran_6.get('masukan_tetap') or [])
        sumber_2 += [x.get('laluan_fail') for x in (butiran_6.get('masukan_bersyarat') or [])]
        pemilih_3 = butiran_6.get('pemilih_lalai') or {}
        for rujukan_5 in sumber_2:
            if rujukan_5 and not (pemilih_3.get(rujukan_5) or {}).get('tajuk_markdown'):
                dimuat_penuh.add(rujukan_5)
        for laluan_fail_2, pemilih_2 in pemilih_3.items():
            tajuk_2 = (pemilih_2 or {}).get('tajuk_markdown')
            if tajuk_2:
                dipilih_mengikut_fail.setdefault(laluan_fail_2, set()).update(
                    arah.strip().casefold() for arah in tajuk_2
                )
    seksyen_yatim = []
    for laluan_fail_2, dipilih_2 in sorted(dipilih_mengikut_fail.items()):
        if laluan_fail_2 in dimuat_penuh:
            continue
        fail_4 = AKAR / laluan_fail_2
        if not fail_4.is_file() or fail_4.suffix.lower() not in {'.md', '.markdown'}:
            continue
        semua_tajuk = [
            padanan_4.group(2).strip()
            for padanan_4 in re.finditer(r'^(#{1,6})\s+(.+?)\s*$', fail_4.read_text(encoding='utf-8'), re.M)
        ]
        yatim_2 = [t for t in semua_tajuk if t.casefold() not in dipilih_2]
        if yatim_2:
            teks_2 = fail_4.read_text(encoding='utf-8')
            saiz_2 = len(teks_2)
            # Kira aksara yang benar-benar tidak sampai ke meja penulis, bukan hanya bilangan
            # seksyen. Bilangan seksyen mengelirukan: fail dengan 146 seksyen kecil kelihatan
            # lebih teruk daripada fail dengan 43 seksyen besar, sedangkan yang penting ialah
            # berapa banyak bahan yang tidak pernah dibaca. Jumlah ini juga yang menentukan
            # sama ada masalahnya boleh diselesaikan dengan menarik seksyen atau mesti dipecah.
            yatim_aksara = saiz_2 - len(_pembina.ekstrak_markdown_tajuk(teks_2, sorted(dipilih_2)))
            seksyen_yatim.append({
                'laluan_fail': laluan_fail_2,
                'bilangan_seksyen': len(yatim_2),
                'jumlah_seksyen': len(semua_tajuk),
                'aksara_yatim': yatim_aksara,
                'aksara_fail': saiz_2,
                'contoh': yatim_2[:4],
            })
    jumlah_yatim_aksara = sum(b['aksara_yatim'] for b in seksyen_yatim)
    ringkasan_yatim = (
        f'{len(seksyen_yatim)} fail, {jumlah_yatim_aksara:,} aksara (~{jumlah_yatim_aksara // 4:,} token) '
        f'tidak sampai ke meja penulis. Ini inventori keputusan pengarang: tarik seksyen melalui '
        f'`rujukan_tambahan`, pecahkan fail, atau buang. Bukan kecacatan yang menghalang penjanaan.'
    )
    butiran_yatim = [
        f"{b['laluan_fail']}: {b['bilangan_seksyen']}/{b['jumlah_seksyen']} seksyen, "
        f"{b['aksara_yatim']:,}/{b['aksara_fail']:,} aksara tidak dipilih — cth: " + '; '.join(b['contoh'])
        for b in sorted(seksyen_yatim, key=lambda b: b['aksara_yatim'], reverse=True)[:10]
    ]
    tambah(
        senarai_hasil,
        'rujukan.tiada_seksyen_yatim',
        not seksyen_yatim,
        ([ringkasan_yatim] + butiran_yatim) if seksyen_yatim else 'setiap seksyen fail sumber ber-pemilih dipilih oleh sekurang-kurangnya satu laluan',
        tahap_keseriusan='AMARAN',
    )

    capaian_semula = baca_yaml('05_KEADAAN/KEADAAN_DASAR_CAPAIAN_SEMULA.yaml')
    luar_talian = '07_ARTIFAK/90_SIMPANAN_KHAS_PENGGUNA'
    luar_talian_ok = luar_talian in capaian_semula.get('lalai_kecualikan', []) and luar_talian not in capaian_semula.get('lalai_sertakan', []) and capaian_semula.get('terang_sahaja', {}).get(luar_talian, {}).get('benarkan_semantik_cari') is False
    tambah(senarai_hasil, 'capaian_semula.pengguna_sahaja', luar_talian_ok, 'storan sejuk hanya jelas' if luar_talian_ok else 'Dasar pengambilan penyimpanan sejuk tidak selamat')

    persetujuan = baca_yaml('05_KEADAAN/KEADAAN_PERSETUJUAN_ADEGAN_INTIM.yaml')
    syarat_2 = persetujuan.get('adegan_mutlak_syarat', {})
    wajib_syarat = {'semua_rekaan', 'minimum_umur', 'umur_diketahui', 'keupayaan_membuat_keputusan_jelas', 'aktif_khusus_persetujuan', 'paksaan_tidak_hadir', 'dilarang_tidak_hadir', 'mutlak_had_tidak_hadir', 'brek_henti_ambang'}
    syarat_ok = wajib_syarat <= set(syarat_2) and persetujuan.get('debaran_boleh_pengecualian') is False and persetujuan.get('dorongan_boleh_tersirat_persetujuan') is False and persetujuan.get('tubuh_respons_boleh_tersirat_persetujuan') is False
    tambah(senarai_hasil, 'dewasa.syarat_wajib', syarat_ok, 'pintu keras dewasa dan invarian tidak bertindih' if syarat_ok else 'konfigurasi pintu dewasa tidak lengkap')

    kontrak = baca_yaml('01_PROJEK/KONTRAK_KANDUNGAN.yaml')
    kontrak_ok = kontrak.get('umur_minimum_ketika_adegan') == 18 and kontrak.get('umur_mesti_diketahui') is True and kontrak.get('debaran_boleh_mengatasi_syarat_wajib') is False and kontrak.get('formula_boleh_mengatasi_syarat_wajib') is False
    tambah(senarai_hasil, 'dewasa.kontrak_kandungan', kontrak_ok, 'Kontrak kandungan melindungi umur dan persetujuan' if kontrak_ok else 'tidak berubah kontrak kandungan')

    kitar_hayat = baca_yaml('00_KAWALAN/DASAR_KITAR_HAYAT.yaml')
    zon_ralat = [z['laluan_fail'] for z in kitar_hayat.get('zon', {}).values() if not (AKAR / z['laluan_fail']).is_dir()]
    tambah(senarai_hasil, 'kitar_hayat.zon', not zon_ralat, zon_ralat or 'Semua zon kitaran hayat wujud.')

    projek = baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')
    if projek.get('fasa_projek') == 'PERMULAAN':
        permulaan_selamat = projek.get('benarkan_penjanaan_prosa') is False and projek.get('benarkan_pemuktamadan_kanon') is False
        tambah(senarai_hasil, 'permulaan.tiada_prosa', permulaan_selamat, 'Prosa dan kanon kekal dilumpuhkan' if permulaan_selamat else 'Pintu mutasi penyediaan awal dibuka')
    else:
        syarat_terikat = baca_yaml('00_KAWALAN/PADANAN_SYARAT_PELAKSANAAN.yaml')
        prosa_laluan_tertakluk_pada_syarat = any(
            g.get('id_syarat') == 'PROSA_PENJANAAN_DIAKTIFKAN' and g.get('dijangka') is True
            for padanan in syarat_terikat.get('padanan', {}).values() for g in padanan
        )
        tambah(senarai_hasil, 'permulaan.tiada_prosa', prosa_laluan_tertakluk_pada_syarat, 'projek meninggalkan PENYEDIAAN AWAL melalui keputusan pengarang yang diluluskan;prosa kekal dihalau oleh pintu masa jalan')


    laras_bahasa = baca_yaml('03_GAYA/LARAS_BAHASA.yaml')
    dbp_ok = laras_bahasa.get('asas_tempatan') == "ms-MY" and laras_bahasa.get('penceritaan', {}).get('dbp_kepatuhan') is True and laras_bahasa.get('dialog', {}).get('perkataan_penggantian_penjanaan') == 'DILARANG'
    tambah(senarai_hasil, 'bahasa.dbp_pencerita', dbp_ok, 'DBP-piawai narasi dan dasar bukan penggantian' if dbp_ok else 'daftar bahasa tidak lengkap')

    dialek_indeks = baca_yaml('06_BAHAN_RUJUKAN/BAHASA/INDEKS_PROFIL_DIALEK.yaml')
    profil_rekod_2 = dialek_indeks.get('profil', {})
    profil_ralat = []
    if len(profil_rekod_2) != 16:
        profil_ralat.append(f"Dijangka mempunyai 16 profil {len(profil_rekod_2)}")
    for id_profil, rekod in profil_rekod_2.items():
        profil_laluan_fail = rekod.get('laluan_fail')
        if not profil_laluan_fail or not (AKAR / profil_laluan_fail).exists():
            profil_ralat.append(f"{id_profil}laluan profil yang hilang")
            continue
        profil = baca_yaml(profil_laluan_fail)
        required = {'bidang_kuasa', 'seragam_di_seluruh_negeri', 'keluarga_dialek', 'kelompok_daerah', 'umum_penanda', 'contoh_penggunaan', 'amaran_tentang_stereotaip', 'keyakinan'}
        if required - set(profil):
            profil_ralat.append(f"{id_profil}: tiada {sorted(required - set(profil))}")
        if profil.get('seragam_di_seluruh_negeri') is not False:
            profil_ralat.append(f"{id_profil}: seragam_di_seluruh_negeri mesti palsu")
        if profil.get('kepekatan_yang_memerlukan_semakan_penutur_jati', 0) > 3:
            profil_ralat.append(f"{id_profil}ambang semakan dialog yang kuat terlalu dibenarkan")
    tambah(senarai_hasil, 'bahasa.profil_dialek', not profil_ralat, profil_ralat or 'semua 16 keadaan/wilayah profil terikat dan lengkap')

    keadaan_suara = baca_yaml('05_KEADAAN/KEADAAN_SUARA_WATAK.yaml')
    suara_senarai_medan = {'ragam_bahasa_di_rumah', 'profil_dialek', 'bahasa_repertoir', 'kata_nama_matriks_oleh_pendengar', 'dialek_kepekatan_oleh_pendengar', 'idiolek', 'terkini_bukaan', 'terkini_partikel', 'terkini_kod_suis'}
    tiada_suara = suara_senarai_medan - set(keadaan_suara.get('skema_suara', {}))
    tambah(senarai_hasil, 'bahasa.keadaan_suara', not tiada_suara, sorted(tiada_suara) or 'negeri suara watak menyokong idiolek dinamik dan memori pengulangan')


    iklim = (baca_yaml('02_KANON/TAKWIM_DUNIA.yaml') or {}).get('iklim') or {}
    cuaca = baca_yaml('05_KEADAAN/KEADAAN_CUACA_DAN_PERSEKITARAN.yaml')
    akustik = baca_yaml('05_KEADAAN/KEADAAN_AKUSTIK_DAN_SUARA.yaml')
    band = iklim.get('malaysia_klimatologi_petunjuk_awal', {}).get('band', [])
    iklim_ok = len(band) == 4 and iklim.get('siang_model') == 'terima_dari_tarikh_masa_latitud_longitud' and iklim.get('dasar_tidak_diketahui') == 'DISIMULASIKAN_KLIMATOLOGI_DENGAN_KEYAKINAN_LABEL'
    tambah(senarai_hasil, 'persekitaran.iklim_takwim', iklim_ok, 'monsun/intermonsoon "Kelompok dan dasar ketidakpastian"' if iklim_ok else 'kalendar iklim tidak lengkap')
    cuaca_senarai_medan = {'cap_masa', 'zon_waktu', 'id_lokasi', 'id_musim', 'jenis_sumber_rujukan', 'keyakinan', 'keutamaan', 'angin', 'permukaan_kebasan', 'suria_fasa', 'bunyi_kesan', 'ringan_kesan'}
    cuaca_tiada = cuaca_senarai_medan - set(cuaca.get('skema_gambaran_semasa', {}))
    tambah(senarai_hasil, 'persekitaran.keadaan_cuaca', not cuaca_tiada, sorted(cuaca_tiada) or 'keadaan cuaca meliputi masa, tempat, hujan, angin, cahaya, bunyi dan kegigihan')
    vokal_senarai_medan = {'garis_dasar', 'semasa_pengubahsuai', 'penghantaran', 'terakhir_peristiwa'}
    vokal_tiada = vokal_senarai_medan - set(akustik.get('skema_watak_vokal', {}))
    bunyi_senarai_medan = {'bunyi_lantai', 'senarai_sumber', 'pendengar_kedudukan', 'kkclusion', 'gema_berulang', 'dominan_bunyi', 'bertopeng_bunyi', 'terkini_perubahan'}
    bunyi_tiada = bunyi_senarai_medan - set(akustik.get('skema_persekitaran_bunyi', {}))
    tambah(senarai_hasil, 'persekitaran.keadaan_vokal_persekitaran_bunyi', not vokal_tiada and not bunyi_tiada, {'vokal_tiada': sorted(vokal_tiada), 'bunyi_tiada': sorted(bunyi_tiada)} if vokal_tiada or bunyi_tiada else 'skema vokal dan akustik lengkap')


    keintiman_ruang = baca_yaml('05_KEADAAN/KEADAAN_RUANG_DAN_PERALATAN_ADEGAN_INTIM.yaml')
    peralatan_senarai_medan = {'id_peralatan', 'kategori', 'pemilik', 'authorised_pengguna', 'lokasi', "material", 'kestabilan', 'keadaan_semasa', 'kebersihan', 'kuasa_atau_bateri', 'profil_bunyi', 'id_persetujuan_aktiviti', 'terakhir_peristiwa'}
    vokal_peristiwa_senarai_medan = {'sumber_rujukan_watak', 'mod', 'status_sukarela', 'komunikatif_niat', 'volum', 'keadaan_nafas', 'kebolehlaksanaan', 'pendengar_tafsiran', 'persetujuan_link', 'kesan_selepas'}
    peralatan_tiada = peralatan_senarai_medan - set(keintiman_ruang.get('skema_peralatan', {}))
    vokal_peristiwa_tiada = vokal_peristiwa_senarai_medan - set(keintiman_ruang.get('skema_vokal_peristiwa', {}))
    tambah(senarai_hasil, 'dewasa.keintiman_vokal_peralatan', not peralatan_tiada and not vokal_peristiwa_tiada, {'peralatan_tiada': sorted(peralatan_tiada), 'vokal_tiada': sorted(vokal_peristiwa_tiada)} if peralatan_tiada or vokal_peristiwa_tiada else 'Acara vokal intim dan peralatan angkasa penuh')
    keadaan_persetujuan = baca_yaml('05_KEADAAN/KEADAAN_PERSETUJUAN_ADEGAN_INTIM.yaml')
    vokal_kontrak_ok = keadaan_persetujuan.get('vokal_isyarat_kontrak', {}).get('diam_bermaksud_persetujuan') is False and 'peralatan_persetujuan' in keadaan_persetujuan
    tambah(senarai_hasil, 'dewasa.vokal_peralatan_persetujuan', vokal_kontrak_ok, 'Kesunyian tidak pernah menjadi persetujuan dan peralatan mempunyai matriks persetujuan yang berasingan.' if vokal_kontrak_ok else 'intim vokal/peralatan kontrak persetujuan tidak lengkap')


    keadaan_makna_tersirat = baca_yaml('05_KEADAAN/KEADAAN_MAKNA_TERSIRAT_DAN_KIASAN.yaml')
    keadaan_pengolahan = baca_yaml('05_KEADAAN/KEADAAN_PENGOLAHAN_ADEGAN.yaml')
    wajib_makna_tersirat = {'permukaan_kandungan', 'awam_matlamat', 'peribadi_matlamat', 'tekanan', 'isyarat_saluran', 'bertujuan_pembaca_inferens', 'pendengar_inferens', 'nilai_sebelum', 'nilai_selepas'}
    pengolahan_kapak = {'pelanjutan_masa_penceritaan', 'kamera_berdekatan', 'tindakan_kekhususan', 'anatomi_kekhususan', 'leksikal_kearahan', 'deria_kepadatan', 'suara_batin_mendalam', 'vokal_butiran', 'persekitaran_integrasi', 'kesan_susulan_penyelesaian'}
    tiada_makna_tersirat = wajib_makna_tersirat - set(keadaan_makna_tersirat.get('skema_detik', {}))
    tiada_kapak = pengolahan_kapak - set(keadaan_pengolahan.get('paksi', {}))
    tambah(senarai_hasil, 'teknik_penulisan.keadaan_makna_tersirat', not tiada_makna_tersirat, sorted(tiada_makna_tersirat) or 'makna tersirat trek permukaan/peribadi Maksud isyarat inferens dan delta')
    tambah(senarai_hasil, 'teknik_penulisan.pengolahan_vektor', not tiada_kapak and len(keadaan_pengolahan.get('paksi', {})) == 10, sorted(tiada_kapak) or 'Rawatan adegan mempunyai sepuluh kapak bebas.')
    keselamatan_syarat_tetap = " ".join(keadaan_pengolahan.get('syarat_tetap', [])).lower()
    tambah(senarai_hasil, 'teknik_penulisan.tiada_automatik_peningkatan', 'tiada peningkatan secara automatik' in keselamatan_syarat_tetap and 'arahan berhenti, kesakitan atau keraguan' in keselamatan_syarat_tetap, 'Rawatan dan brek tidak linear adalah jelas')


    artifak_senarai_jenis = baca_yaml('00_KAWALAN/DAFTAR_JENIS_ARTIFAK.yaml')
    artifak_ralat = []
    for jenis_artifak, rekod in artifak_senarai_jenis.get('senarai_jenis', {}).items():
        skema_laluan_fail = rekod.get('skema')
        if not skema_laluan_fail or not (AKAR / skema_laluan_fail).exists():
            artifak_ralat.append(f"{jenis_artifak}: skema tiada")
            continue
        skema = baca_yaml(skema_laluan_fail)
        if skema.get('jenis_artifak') != jenis_artifak or not skema.get('medan_kandungan_wajib') or not rekod.get('penerbit_laluan'):
            artifak_ralat.append(f"{jenis_artifak}skema atau laluan pengeluar tidak lengkap")
    tambah(senarai_hasil, 'penyusun.artifak_senarai_jenis', not artifak_ralat, artifak_ralat or 'Semua artifak jenis mempunyai skema dan laluan pengeluar yang dibenarkan.')
    enjin_penyusun = baca_yaml('04_ENJIN/17_ENJIN_PENYUSUN_MANUSKRIP.yaml')
    penyusun_alat = (AKAR / '11_ALAT/susun_manuskrip.py').read_text(encoding="utf-8")
    promosi_alat = (AKAR / '11_ALAT/penguncian_v16.py').read_text(encoding="utf-8")
    penyusun_ok = enjin_penyusun.get('dasar_kegagalan') and 'JANGAN_SEKALI_KALI_TULIS_GANTI' in enjin_penyusun['dasar_kegagalan'] and 'sahkan_kunci' in penyusun_alat and 'senarai_laluan_fail' in penyusun_alat
    promosi_ok = 'DAFTAR_JENIS_ARTIFAK' in promosi_alat and 'medan_kandungan_wajib' in promosi_alat and 'rekod_penguncian' in promosi_alat
    promosi_laporan_ok = all(token in promosi_alat for token in ['laporan_sahkan_pengesah','PENGESAH_LAPORAN_TIDAK_SEPADAN','sumber_sha256','WAJIB_LAPORAN_SYARAT_KELULUSAN','sahkan_kelulusan'])
    tambah(senarai_hasil, 'penyusun.boleh_dilaksanakan', penyusun_ok, 'Pengkompil bukan penulisan berlebihan deterministik mengesahkan kunci dan mengeluarkan senarai' if penyusun_ok else 'penyusun enjin/alat tidak lengkap')
    tambah(senarai_hasil, 'penyusun.promosi_kontrak', promosi_ok, 'promosi menguatkuasakan skema jenis dan rekod kunci pendamping' if promosi_ok else 'alat promosi tidak menguatkuasakan kontrak artifak')
    tambah(senarai_hasil, 'penyusun.laporan_ditandatangani_pengesah', promosi_laporan_ok, 'Semakan statik pendawaian sahaja; regresi v1.6 menguji tandatangan skop dan laporan yang dikira semula' if promosi_laporan_ok else 'promosi mempercayai tuntutan yang tidak ditandatangani atau basi')
    bukti = baca_yaml('02_KANON/LEJAR_BUKTI_PENYELIDIKAN.yaml')
    bukti_senarai_medan = {'sumber_rujukan_url_atau_arkib', 'diterbitkan_pada', 'diakses_pada', 'terpakai_ke_tempat', 'sah_dari', 'sah_ke', 'keyakinan'}
    tiada_bukti = bukti_senarai_medan - set(bukti.get('skema_entri', {}))
    tambah(senarai_hasil, 'asal_usul.skema_bukti', not tiada_bukti, sorted(tiada_bukti) or 'Pengenalan sumber kebolehgunaan dan keyakinan')


    warisan_pemegang_tempat = "T" + "BD"
    kosong_pemegang_tempat = []
    for calon in AKAR.rglob("*"):
        if not calon.is_file() or "__pycache__" in calon.parts or calon.suffix not in {".yaml", ".md", ".py"}:
            continue
        try:
            kandungan = calon.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if re.search(rf"\b{re.escape(warisan_pemegang_tempat)}\b", kandungan):
            kosong_pemegang_tempat.append(calon.relative_to(AKAR).as_posix())
    tambah(senarai_hasil, 'belum_diputuskan.tiada_kosong_pemegang_tempat', not kosong_pemegang_tempat, kosong_pemegang_tempat or 'Tiada pemegang tempat kosong kekal')
    dasar_belum_diputuskan = baca_yaml('00_KAWALAN/DASAR_MEDAN_BELUM_DIPUTUSKAN.yaml')
    masukan_beratur = baca_yaml('01_PROJEK/MAKLUMAT_YANG_DIPERLUKAN_DARIPADA_PENGARANG.yaml')
    penyelesaian_ok = dasar_belum_diputuskan.get('dilarang_pemegang_tempat') == 'WARISAN_KOSONG_PEMEGANG_TEMPAT' and all(butiran_2.get('soalan') and butiran_2.get('laluan_sasaran') and butiran_2.get('menyekat') for butiran_2 in masukan_beratur.get('keputusan', []))
    tambah(senarai_hasil, 'belum_diputuskan.arahan', penyelesaian_ok, 'Semua pilihan projek yang belum diselesaikan mempunyai arahan kecerdasan buatan yang jelas.' if penyelesaian_ok else 'arahan lapangan yang tidak dapat diselesaikan')
    padanan_data = baca_yaml('00_KAWALAN/PADANAN_MEDAN_BELUM_DIPUTUSKAN.yaml')
    dikecualikan_padanan = set(padanan_data.get('dikecualikan_meta_senarai_fail', []))
    def kumpul_belum_diputuskan(nilai_2, prefix=""):
        ditemui = []
        if isinstance(nilai_2, dict):
            for key, anak in nilai_2.items():
                anak_awalan = f"{prefix}.{key}" if prefix else str(key)
                ditemui.extend(kumpul_belum_diputuskan(anak, anak_awalan))
        elif isinstance(nilai_2, list):
            for indeks, anak in enumerate(nilai_2):
                ditemui.extend(kumpul_belum_diputuskan(anak, f"{prefix}[{indeks}]"))
        elif nilai_2 == 'WAJIB_BELUM_DIPUTUSKAN':
            ditemui.append(prefix)
        return ditemui
    sebenar_belum_diputuskan = set()
    for calon in AKAR.rglob("*.yaml"):
        rel = calon.relative_to(AKAR).as_posix()
        if rel in dikecualikan_padanan or rel.startswith('09_REKOD/') or rel.startswith('12_RINTIS/pelaksanaan/'):
            continue
        for laluan_medan in kumpul_belum_diputuskan(baca_yaml(rel)):
            sebenar_belum_diputuskan.add((rel, laluan_medan))
    terikat_belum_diputuskan = {(butiran_2.get('laluan_sasaran'), butiran_2.get('laluan_medan')) for butiran_2 in padanan_data.get('padanan', [])}
    senarai_id_keputusan = {butiran_2.get('id_keputusan') for butiran_2 in masukan_beratur.get('keputusan', [])}
    tidak_sah_padanan = [butiran_2 for butiran_2 in padanan_data.get('padanan', []) if not butiran_2.get('kaedah') or not butiran_2.get('arahan_kerja') or (butiran_2.get('kaedah') == 'PENGARANG_KEPUTUSAN' and butiran_2.get('id_keputusan') not in senarai_id_keputusan)]
    padanan_ralat = {'tiada': sorted(sebenar_belum_diputuskan - terikat_belum_diputuskan), 'lapuk': sorted(terikat_belum_diputuskan - sebenar_belum_diputuskan), 'tidak_sah': tidak_sah_padanan}
    tambah(senarai_hasil, 'belum_diputuskan.padanan', not any(padanan_ralat.values()), padanan_ralat if any(padanan_ralat.values()) else f"semua {len(sebenar_belum_diputuskan)} Bidang tidak dapat diselesaikan operasi mempunyai pengikatan resolusi langsung")

    profil_pelaksanaan = baca_yaml('01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml')
    senarai_profil_keupayaan = baca_yaml('00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml').get('profil', {})
    profil_aktif = senarai_profil_keupayaan.get(profil_pelaksanaan.get('profil_aktif'), {})
    aktif_peruntukan = profil_aktif.get('peruntukan_keluaran', {})
    perkataan_had_ok = (
        profil_pelaksanaan.get('had_pengarang_dilaporkan', {}).get('nilai') == 800
        and profil_pelaksanaan.get('had_pengarang_dilaporkan', {}).get("unit") == 'PERKATAAN'
        and aktif_peruntukan.get('nilai_had_mutlak') == 800
        and aktif_peruntukan.get("unit") == 'PERKATAAN'
        and aktif_peruntukan.get('skop') == 'KESELURUHAN_RESPONS'
    )
    tambah(senarai_hasil, 'masa_pelaksanaan.keluaran_had_800_perkataan', perkataan_had_ok, 'Profil pengeluaran aktif dicapped dengan keras pada 800 perkataan setiap respons' if perkataan_had_ok else {'profil_aktif': profil_pelaksanaan.get('profil_aktif'), 'peruntukan': aktif_peruntukan})

    permulaan_v14 = (AKAR / '00_KAWALAN/SPESIFIKASI_PERMULAAN_v1.5.md').read_text(encoding="utf-8")
    permulaan_ok = all(token in permulaan_v14 for token in ["maksimum 800 patah perkataan", 'MATRIKS_SYARAT_MUTU.yaml', 'kitar_hayat_artifak.py'])
    tambah(senarai_hasil, 'masa_pelaksanaan.permulaan_spesifikasi_v14', permulaan_ok, 'v1.4 arahan pembinaan induk mengikat masa larian 800 perkataan, matriks kualiti dan kitaran hayat' if permulaan_ok else 'V1.4 penyediaan awal lampiran tambahan tidak lengkap')

    dasar_konteks = baca_yaml('00_KAWALAN/DASAR_KONTEKS.yaml')
    konteks_ok = (
        dasar_konteks.get('prinsip', {}).get('senyap_pemotongan') == 'DILARANG'
        and dasar_konteks.get('prinsip', {}).get('tepat_artifak_penyelesaian') is True
        and 'GAGAL_KONTEKS_MELEBIHI_HAD' in dasar_konteks.get('melebihi_had_urutan', [])
    )
    tambah(senarai_hasil, 'masa_pelaksanaan.konteks_fail_ditutup', konteks_ok, 'konteks memerlukan artifak yang tepat dan gagal ditutup tanpa gangguan senyap' if konteks_ok else 'dasar limpahan konteks')

    matriks_mutu = baca_yaml('00_KAWALAN/MATRIKS_SYARAT_MUTU.yaml')
    wajib_proses = {
        'PROJEK_PENGAMBILAN', 'WATAK_KANON', 'PLOT_RINGKAS', 'PLOT_TERPERINCI', 'RANCANGAN_ADEGAN', 'RANCANGAN_KEINTIMAN',
        'KONTEKS_PENYUSUNAN', 'ARAHAN_SUSUN', 'MODEL_RESPONS_IMPORT', 'SEGMEN_PROSA', 'SEGMEN_PENYUSUNAN',
        'MELAYU_JAMINAN_MUTU', 'KESINAMBUNGAN_JAMINAN_MUTU', 'GAYA_JAMINAN_MUTU', 'EDITORIAL_TAMPALAN', 'KELULUSAN_KUNCI', 'KITAR_HAYAT_ARTIFAK', 'PERUBAHAN_KEADAAN_LAKSANAKAN',
        'MANUSKRIP_SUSUN', 'KELUARAN_VERSI',
    }
    mutu_tiada = sorted(wajib_proses - set(matriks_mutu.get('proses', {})))
    mutu_kosong = sorted(key for key, nilai_2 in matriks_mutu.get('proses', {}).items() if not nilai_2.get('semakan'))
    tambah(senarai_hasil, 'masa_pelaksanaan.mutu_syarat_liputan', not mutu_tiada and not mutu_kosong, {'tiada': mutu_tiada, 'kosong': mutu_kosong} if mutu_tiada or mutu_kosong else f"{len(wajib_proses)} Proses pengeluaran mempunyai senarai semak")

    masa_pelaksanaan_padanan = baca_yaml('00_KAWALAN/PADANAN_SYARAT_PELAKSANAAN.yaml').get('padanan', {})
    padanan_laluan_ralat = sorted(id_laluan for id_laluan in masa_pelaksanaan_padanan if id_laluan not in laluan_3)
    tambah(senarai_hasil, 'masa_pelaksanaan.syarat_padanan', not padanan_laluan_ralat, padanan_laluan_ralat or 'semua pengikatan gerbang boleh laku leraikan laluan')

    # Panggilan watak: kanun, bukan hiasan.  Setiap fail watak mesti mempunyai blok
    # panggilan lengkap, tiada dua watak boleh berkongsi nama intim atau nama umum,
    # dan protagonis dipanggil "Rie" sahaja (keputusan pengarang 29 Nov 2026).
    medan_panggilan_wajib = ('naratif', 'umum', 'oleh_protagonis', 'kepada_protagonis', 'intim')
    panggilan_ralat = []
    nama_intim = {}
    nama_umum = {}
    for laluan_fail in sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml')):
        dokumen_watak = yaml.safe_load(laluan_fail.read_text(encoding='utf-8')) or {}
        watak = dokumen_watak.get('watak') or {}
        id_watak = dokumen_watak.get('id_watak') or laluan_fail.stem
        blok_panggilan = watak.get('panggilan') or {}
        if not blok_panggilan:
            panggilan_ralat.append(f'{id_watak}: tiada blok panggilan')
            continue
        hilang = [medan for medan in medan_panggilan_wajib if not str(blok_panggilan.get(medan) or '').strip()]
        if hilang:
            panggilan_ralat.append(f'{id_watak}: medan kosong {hilang}')
        intim = str(blok_panggilan.get('intim') or '').strip()
        umum = str(blok_panggilan.get('umum') or '').strip()
        if intim and not intim.startswith(('-', '—')):
            nama_intim.setdefault(intim, []).append(id_watak)
        if umum:
            nama_umum.setdefault(umum, []).append(id_watak)
    # Istilah kekeluargaan (Mak, Ayah, Nek, Kak, Abang, Datuk) ialah istilah peranan, bukan nama
    # peribadi — ia boleh berulang. Hanya nama peribadi mesti unik.
    indeks_watak = baca_yaml('02_KANON/PANDUAN_WATAK.yaml')
    istilah_boleh_berulang = set((indeks_watak.get('peraturan_panggilan') or {}).get('istilah_kekeluargaan_boleh_berulang') or [])
    bertindih_intim = {nama: senarai for nama, senarai in nama_intim.items() if len(senarai) > 1 and nama not in istilah_boleh_berulang}
    bertindih_umum = {nama: senarai for nama, senarai in nama_umum.items() if len(senarai) > 1 and nama not in istilah_boleh_berulang}
    tambah(senarai_hasil, 'kanon.panggilan_watak_lengkap', not panggilan_ralat, panggilan_ralat or 'setiap fail watak mempunyai blok panggilan lengkap')
    tambah(senarai_hasil, 'kanon.panggilan_tiada_perlanggaran', not bertindih_intim and not bertindih_umum, {'intim': bertindih_intim, 'umum': bertindih_umum} if (bertindih_intim or bertindih_umum) else 'tiada dua watak berkongsi nama intim atau nama umum')

    panggilan_kanon = [AKAR / '02_KANON' / 'PANDUAN_WATAK.yaml'] + sorted((AKAR / '02_KANON' / 'PANDUAN_WATAK').glob('WATAK-*.yaml'))
    ayie = []
    for laluan_fail in panggilan_kanon:
        dokumen_kanon = yaml.safe_load(laluan_fail.read_text(encoding='utf-8')) or {}
        nilai_panggilan = []
        for entri in (dokumen_kanon.get('senarai_watak') or {}).values():
            nilai_panggilan.append(str(entri.get('nama_panggilan') or ''))
        blok = ((dokumen_kanon.get('watak') or {}).get('panggilan')) or {}
        nilai_panggilan.extend(str(v) for v in blok.values())
        relatif = laluan_fail.relative_to(AKAR).as_posix()
        # KEPUTUSAN-035/038 (29-30 Nov 2026): 'Ayie' = panggilan keluarga;
        # 'Rie' = umum. 'Ayie' HANYA dibenarkan dalam fail watak keluarga.
        if relatif not in KELUARGA_AYIE and any('Ayie' in nilai for nilai in nilai_panggilan):
            ayie.append(relatif)
    tambah(senarai_hasil, 'kanon.panggilan_protagonis_tunggal', not ayie, ayie or "protagonis dipanggil 'Rie' umum / 'Ayie' keluarga (KEPUTUSAN-035/038) — tiada 'Ayie' luar keluarga")

    daftar_pengesah = baca_yaml('08_PENGESAH/DAFTAR_PENGESAH.yaml')
    pengesah_tiada = [v['laluan_fail'] for v in daftar_pengesah.get('pengesah', []) if not (AKAR / v['laluan_fail']).exists()]
    tambah(senarai_hasil, 'pengesah.daftar', not pengesah_tiada, pengesah_tiada or 'Semua pengesahan wujud')

    gagal = sum(1 for butiran_2 in senarai_hasil if butiran_2["status"] == 'GAGAL')
    amaran = sum(1 for butiran_2 in senarai_hasil if butiran_2["status"] == 'AMARAN')
    laporan = {
        'id_laporan': 'SISTEM-PENGESAHAN-TERKINI',
        'masa_dijana': datetime.now(timezone.utc).isoformat(),
        "status": 'LULUS' if gagal == 0 else 'GAGAL',
        'lulus': sum(1 for butiran_2 in senarai_hasil if butiran_2["status"] == 'LULUS'),
        'amaran': amaran,
        'gagal': gagal,
        'ujian': senarai_hasil,
    }
    if write_report:
        (AKAR / '09_REKOD' / 'LAPORAN_PENGESAHAN.yaml').write_text(yaml.safe_dump(laporan, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return laporan


if __name__ == "__main__":
    laporan = sahkan(write_report=True)
    print(f"{laporan['status']}: {laporan['lulus']} lulus, {laporan['amaran']} amaran, {laporan['gagal']} gagal")
    for hasil in laporan['ujian']:
        if hasil["status"] != 'LULUS':
            print(f"- {hasil['status']} {hasil['id_uji']}: {hasil['butiran']}")
    sys.exit(0 if laporan["status"] == 'LULUS' else 1)
