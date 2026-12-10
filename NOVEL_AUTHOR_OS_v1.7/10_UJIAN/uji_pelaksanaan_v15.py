from __future__ import annotations

from copy import deepcopy
import hashlib
from pathlib import Path
import sys
import subprocess
import tempfile

import yaml

AKAR = Path(__file__).resolve().parents[1]
ALATAN = AKAR / '11_ALAT'
if str(ALATAN) not in sys.path:
    sys.path.insert(0, str(ALATAN))

from pembina_pakej_konteks import bina_konteks_pakej, ekstrak_markdown_tajuk, pilih_kandungan
from pencari_artifak import sahkan_kunci_integriti
from pengurus_urus_niaga_perubahan import simulasi
from kitar_hayat_artifak import peralihan, peralihan_peraturan
from penyemak_bahasa_melayu import jalankan_melayu_jaminan_mutu
from penyesuai_luaran_manual import dasar_semakan_awal, sediakan
from luluskan_artifak import laporan_sahkan_pengesah
from penyusun_arahan import susun_arahan
from pelaksana_audit_mutu import jalankan_mutu_audit
from penghurai_dan_pembaik_respons import import_respons
from asas_pelaksanaan import KegagalanPelaksanaan, tulis_yaml_secara_atom, kira_perkataan, cincangan_sha256_fail
from penyemak_syarat_pelaksanaan import sahkan_syarat
from penyusun_segmen import cantum_segmen


def masa_pelaksanaan_ujian():
    senarai_hasil = []

    def tambah(id_uji, lulus, butiran):
        senarai_hasil.append({'id_uji': id_uji, 'lulus': bool(lulus), 'butiran': butiran})

    permintaan = '12_RINTIS/PROJEK_RINTIS_MINIMUM/permintaan_konteks.yaml'
    simulasi_2 = AKAR / '12_RINTIS/PROJEK_RINTIS_MINIMUM/contoh_respons.txt'
    pakej = bina_konteks_pakej(permintaan)
    pakej_ulang = bina_konteks_pakej(permintaan)
    tambah('v14.konteks.sedia', pakej["status"] == 'SEDIA', pakej["status"])
    tambah('v14.konteks.deterministik_cap_jari', pakej['pakej_sha256'] == pakej_ulang['pakej_sha256'], pakej['pakej_sha256'])
    tambah('v14.konteks.terang_unit', pakej['kontrak_keluaran']['peruntukan']["unit"] == 'PERKATAAN', pakej['kontrak_keluaran']['peruntukan'])
    tambah('v14.konteks.mutlak_800', pakej['kontrak_keluaran']['peruntukan']['nilai_had_mutlak'] == 800, pakej['kontrak_keluaran']['peruntukan'])
    tambah('v14.respons.lekapan_bawah_800', kira_perkataan(simulasi_2.read_text(encoding="utf-8")) <= 800, kira_perkataan(simulasi_2.read_text(encoding="utf-8")))

    syarat = sahkan_syarat('LALUAN-RINTIS-PERCUBAAN', permintaan)
    tambah('v14.syarat.rintis', syarat["status"] == 'LULUS', syarat['hasil'])

    with tempfile.TemporaryDirectory(prefix='masa-pelaksanaan-v14-', dir=AKAR / '10_UJIAN') as sementara:
        laluan_sementara = Path(sementara)
        konteks_laluan_fail = laluan_sementara / 'konteks.yaml'
        arahan_laluan_fail = laluan_sementara / 'arahan.md'
        segmen_laluan_fail = laluan_sementara / 'segmen.yaml'
        draf_laluan_fail = laluan_sementara / 'draf.yaml'
        jaminan_mutu_laluan_fail = laluan_sementara / 'jaminan_mutu.yaml'
        audit_laluan_fail = laluan_sementara / "audit.yaml"
        tulis_yaml_secara_atom(konteks_laluan_fail, pakej)

        tiada_dasar_permintaan = laluan_sementara / 'tiada-dasar-permintaan.yaml'
        permintaan_data = yaml.safe_load((AKAR / permintaan).read_text(encoding="utf-8"))
        permintaan_data.pop('dasar_penyedia', None)
        tulis_yaml_secara_atom(tiada_dasar_permintaan, permintaan_data)
        try:
            dasar_semakan_awal(str(tiada_dasar_permintaan))
            dasar_ralat = 'TIADA_RALAT'
        except KegagalanPelaksanaan as exc:
            dasar_ralat = exc.kod
        tambah('v14.penyedia.dasar_semakan_awal', dasar_ralat == 'WAJIB_PENYEDIA_DASAR_PERAKUAN', dasar_ralat)

        diduduki_berkas = laluan_sementara / 'diduduki-berkas'
        diduduki_berkas.mkdir()
        (diduduki_berkas / 'arahan.md').write_text('diduduki', encoding="utf-8")
        try:
            sediakan(permintaan, str(diduduki_berkas))
            berkas_ralat = 'TIADA_RALAT'
        except KegagalanPelaksanaan as exc:
            berkas_ralat = exc.kod
        tambah(
            'v14.penyedia.berkas_semakan_awal_ialah_atom',
            berkas_ralat == 'TOLAK_TULIS_GANTI' and not (diduduki_berkas / 'pakej_konteks.yaml').exists(),
            berkas_ralat,
        )
        arahan_model, nilai_cincangan = susun_arahan(konteks_laluan_fail)
        arahan_laluan_fail.write_text(arahan_model, encoding="utf-8")
        istilah_lama = ('droppable', 'natural_sahaja', 'dasar_indonesianism', 'salam_sejahtera_ejaan')
        tambah('v15.arahan.istilah_bahasa_melayu',
               all(kata not in arahan_model for kata in istilah_lama)
               and 'boleh_digugurkan' in arahan_model and 'ejaan_bahasa_percakapan' in arahan_model,
               'Semak istilah pada arahan yang benar-benar disusun untuk model.')
        try:
            ekstrak_markdown_tajuk('# Bab\nKata Rahsia muncul dalam isi.\n', ['Bab', 'Rahsia'])
            ralat_tajuk = None
        except KegagalanPelaksanaan as exc:
            ralat_tajuk = exc.kod
        tambah('v15.konteks.semua_tajuk_mesti_wujud',
               ralat_tajuk == 'RUJUKAN_ARAH_TIDAK_DITEMUI', ralat_tajuk)
        pilihan, _ = pilih_kandungan(AKAR / '00_KAWALAN/DASAR_KONTEKS.yaml',
                                     {'yaml_laluan': ['lapisan.L0_SYARAT_TETAP.droppable']}, {}, True)
        tambah('v15.konteks.pemilih_lama_menggunakan_nama_semasa',
               pilihan == {'lapisan.L0_SYARAT_TETAP.boleh_digugurkan': False}, pilihan)
        tambah('v14.arahan.penanda', '---MULA_RESPONS_SISTEM_PENGARANG---' in arahan_model and '800 PERKATAAN' in arahan_model, nilai_cincangan)

        artifak, ditulis, ukuran = import_respons(simulasi_2, konteks_laluan_fail, segmen_laluan_fail)
        tambah('v14.import.jenis', artifak['jenis_artifak'] == 'SEGMEN_PROSA', artifak['jenis_artifak'])
        tambah('v14.import.had', ukuran['nilai'] <= 800 and ukuran["unit"] == 'PERKATAAN', ukuran)
        tambah('v14.import.dicadangkan', artifak["status"] == 'DRAF' and artifak['kuasa_rujukan'] == 'DICADANGKAN', f"{artifak['status']}/{artifak['kuasa_rujukan']}")

        had_berakhir = laluan_sementara / 'berakhir-had.txt'
        had_berakhir.write_text(" ".join(["perkataan"] * 801), encoding="utf-8")
        try:
            import_respons(had_berakhir, konteks_laluan_fail, laluan_sementara / 'sepatutnya-tidak-wujud.yaml')
            berakhir_had_kod = 'TIADA_RALAT'
        except KegagalanPelaksanaan as exc:
            berakhir_had_kod = exc.kod
        tambah('v14.import.menolak_berakhir_800_perkataan', berakhir_had_kod == 'KELUARAN_PERUNTUKAN_MELEBIHI', berakhir_had_kod)

        cacat = laluan_sementara / 'cacat.txt'
        cacat.write_text("Respons tanpa penanda wajib.", encoding="utf-8")
        try:
            import_respons(cacat, konteks_laluan_fail, laluan_sementara / 'cacat-keluaran.yaml')
            cacat_kod = 'TIADA_RALAT'
        except KegagalanPelaksanaan as exc:
            cacat_kod = exc.kod
        tambah('v14.import.menolak_tiada_pembungkus', cacat_kod == 'RESPONS_PENANDA_TIADA', cacat_kod)

        jaminan_mutu = jalankan_melayu_jaminan_mutu(ditulis)
        tulis_yaml_secara_atom(jaminan_mutu_laluan_fail, jaminan_mutu)
        tambah('v14.melayu_jaminan_mutu.pelaksanaan', jaminan_mutu["status"] in {'LULUS', 'AMARAN'}, jaminan_mutu["status"])
        if jaminan_mutu["status"] == 'LULUS':
            bahasa_audit = jalankan_mutu_audit(
                'MELAYU_JAMINAN_MUTU',
                ditulis,
                {'laporan_melayu_jaminan_mutu': str(jaminan_mutu_laluan_fail)},
                '12_RINTIS/PROJEK_RINTIS_MINIMUM/perakuan.yaml',
            )
            tambah('v14.mutu.bukti_terikat_ke_subjek', bahasa_audit["status"] == 'LULUS', bahasa_audit["status"])

            lapuk_subjek = laluan_sementara / 'lapuk-subjek.yaml'
            lapuk_laporan_laluan_fail = laluan_sementara / 'lapuk-laporan.yaml'
            tulis_yaml_secara_atom(lapuk_subjek, artifak)
            laporan_lapuk = jalankan_melayu_jaminan_mutu(lapuk_subjek)
            tulis_yaml_secara_atom(lapuk_laporan_laluan_fail, laporan_lapuk)
            berubah = deepcopy(artifak)
            berubah['kandungan']['segmen_prosa'] += 'Perubahan.'
            tulis_yaml_secara_atom(lapuk_subjek, berubah)
            lapuk_audit = jalankan_mutu_audit(
                'MELAYU_JAMINAN_MUTU',
                lapuk_subjek,
                {'laporan_melayu_jaminan_mutu': str(lapuk_laporan_laluan_fail)},
                '12_RINTIS/PROJEK_RINTIS_MINIMUM/perakuan.yaml',
            )
            tambah('v14.mutu.lapuk_bukti_ditolak', lapuk_audit["status"] == 'GAGAL', lapuk_audit["status"])

        audit = jalankan_mutu_audit('KONTEKS_PENYUSUNAN', konteks_laluan_fail, {})
        tulis_yaml_secara_atom(audit_laluan_fail, audit)
        tambah('v14.mutu.konteks', audit["status"] == 'LULUS', audit["status"])
        padanan = laporan_sahkan_pengesah(konteks_laluan_fail, str(audit_laluan_fail))
        tambah('v14.mutu.ditandatangani_laporan_padanan', padanan["status"] == 'LULUS' and padanan['subjek_sha256'] == cincangan_sha256_fail(konteks_laluan_fail), padanan)

        disekat_audit = jalankan_mutu_audit('SEGMEN_PROSA', segmen_laluan_fail, {})
        tambah('v14.mutu.manual_perakuan_menyekat', disekat_audit["status"] == 'DISEKAT', disekat_audit["status"])

        dipasang = cantum_segmen([str(segmen_laluan_fail)], str(draf_laluan_fail), 'RINTIS-PROSA-DRAF-001', 'Rintis prosa')
        draf = yaml.safe_load(dipasang.read_text(encoding="utf-8"))
        tambah('v14.segmen.cantum', draf['jenis_artifak'] == 'DRAF_PROSA' and draf['kandungan']['laporan_olah']['bilangan_segmen'] == 1, draf['kandungan']['laporan_olah'])

        keadaan_laluan_fail = laluan_sementara / 'keadaan.yaml'
        keadaan_laluan_fail.write_text('balas: 0\n', encoding="utf-8")
        spesifikasi_laluan_fail = laluan_sementara / 'urus_niaga.yaml'
        spesifikasi = {
            'id_urus_niaga': 'UJI-TX-001',
            'versi_asas': [{'laluan_fail': keadaan_laluan_fail.relative_to(AKAR).as_posix(), "sha256": cincangan_sha256_fail(keadaan_laluan_fail)}],
            'perubahan_keadaan': [{
                'id_perubahan': "D-001", 'id_peristiwa': "E-001", 'laluan_sasaran': keadaan_laluan_fail.relative_to(AKAR).as_posix(),
                'laluan_json': 'balas', 'sebelum': 0, 'selepas': 1, 'sebab': 'uji', 'artifak_sumber': 'UJI',
            }],
        }
        tulis_yaml_secara_atom(spesifikasi_laluan_fail, spesifikasi)
        tx = simulasi(spesifikasi_laluan_fail.relative_to(AKAR).as_posix())
        tambah('v14.urus_niaga.simulasi', tx["status"] == 'LULUS' and tx['bilangan_perubahan_keadaan'] == 1, tx)
        diduduki_tx_keluaran = laluan_sementara / 'diduduki-urus-niaga-laporan.yaml'
        tulis_yaml_secara_atom(diduduki_tx_keluaran, {'diduduki': True})
        tx_proses = subprocess.run(
            [
                sys.executable,
                str(AKAR / '11_ALAT/pengurus_urus_niaga_perubahan.py'),
                spesifikasi_laluan_fail.relative_to(AKAR).as_posix(),
                '--laksanakan',
                '--token-kelulusan', 'LULUSKAN:UJI-TX-001',
                '--keluaran', diduduki_tx_keluaran.relative_to(AKAR).as_posix(),
            ],
            cwd=AKAR,
            capture_output=True,
            text=True,
            check=False,
        )
        keadaan_selepas_semakan_awal = yaml.safe_load(keadaan_laluan_fail.read_text(encoding="utf-8"))
        tambah(
            'v14.urus_niaga.keluaran_semakan_awal_ialah_atom',
            tx_proses.returncode == 2 and keadaan_selepas_semakan_awal['balas'] == 0,
            tx_proses.stdout.strip(),
        )

        kitar_hayat_sumber_rujukan = AKAR / '07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/UJI-KITAR_HAYAT-SEMAKAN_AWAL__v001.yaml'
        kitar_hayat_sasaran = AKAR / '07_ARTIFAK/10_DALAM_SEMAKAN/UJI-KITAR_HAYAT-SEMAKAN_AWAL__v001.yaml'
        sedia_ada_resit = laluan_sementara / 'sedia-ada-resit.yaml'
        kitar_hayat_sumber_rujukan.unlink(missing_ok=True)
        kitar_hayat_sasaran.unlink(missing_ok=True)

        dikunci_lekapan_laluan_fail = laluan_sementara / 'dikunci-lekapan.yaml'
        kunci_lekapan_laluan_fail = laluan_sementara / 'dikunci-lekapan.lock.yaml'
        dikunci_lekapan = {
            'id_dokumen': 'UJI-KUNCI-INTEGRITI',
            'jenis_artifak': 'DRAF_PROSA',
            'versi': 1,
            "status": 'DILULUSKAN_DAN_DIKUNCI',
            'rekod_penguncian': kunci_lekapan_laluan_fail.relative_to(AKAR).as_posix(),
            'kandungan': {'prosa': "Teks ujian."},
        }
        sebelum_penguncian_teks = yaml.safe_dump(dikunci_lekapan, sort_keys=False, allow_unicode=True)
        sebelum_penguncian_nilai_cincangan = hashlib.sha256(sebelum_penguncian_teks.encode("utf-8")).hexdigest()
        dikunci_lekapan["sha256"] = sebelum_penguncian_nilai_cincangan
        tulis_yaml_secara_atom(dikunci_lekapan_laluan_fail, dikunci_lekapan)
        tulis_yaml_secara_atom(kunci_lekapan_laluan_fail, {
            'dikunci_laluan_fail': dikunci_lekapan_laluan_fail.relative_to(AKAR).as_posix(),
            'sha256_bagi_sebelum_penguncian_muatan': sebelum_penguncian_nilai_cincangan,
        })
        try:
            sahkan_kunci_integriti(dikunci_lekapan_laluan_fail, dikunci_lekapan)
            kunci_hasil = 'LULUS'
        except KegagalanPelaksanaan as exc:
            kunci_hasil = exc.kod
        tambah('v14.lock.integriti_disahkan', kunci_hasil == 'LULUS', kunci_hasil)
        tekan_lekapan = deepcopy(dikunci_lekapan)
        tekan_lekapan['kandungan']['prosa'] = "Teks telah diubah."
        try:
            sahkan_kunci_integriti(dikunci_lekapan_laluan_fail, tekan_lekapan)
            tanjakan_hasil = 'TIADA_RALAT'
        except KegagalanPelaksanaan as exc:
            tanjakan_hasil = exc.kod
        tambah('v14.lock.tanjakan_ditolak', tanjakan_hasil == 'KUNCI_NILAI_CINCANGAN_TIDAK_SEPADAN', tanjakan_hasil)
        tulis_yaml_secara_atom(kitar_hayat_sumber_rujukan, {
            'id_dokumen': 'UJI-KITAR-HAYAT-SEMAKAN-AWAL', 'jenis_artifak': 'SEGMEN_PROSA',
            'versi': 1, "status": 'DRAF', 'kuasa_rujukan': 'DICADANGKAN', 'kandungan': {},
        })
        tulis_yaml_secara_atom(sedia_ada_resit, {'diduduki': True})
        try:
            peralihan(str(kitar_hayat_sumber_rujukan), 'serahkan', 'UJI', "", str(sedia_ada_resit))
            kitar_hayat_ralat = 'TIADA_RALAT'
        except KegagalanPelaksanaan as exc:
            kitar_hayat_ralat = exc.kod
        tambah(
            'v14.kitar_hayat.resit_semakan_awal_ialah_atom',
            kitar_hayat_ralat == 'TOLAK_TULIS_GANTI' and kitar_hayat_sumber_rujukan.exists() and not kitar_hayat_sasaran.exists(),
            kitar_hayat_ralat,
        )
        kitar_hayat_sumber_rujukan.unlink(missing_ok=True)
        kitar_hayat_sasaran.unlink(missing_ok=True)

    tambah('v14.kitar_hayat.serahkan', peralihan_peraturan('DRAF', 'serahkan')['status_ke'] == 'DALAM_SEMAKAN', 'DRAF->DALAM_SEMAKAN')
    try:
        peralihan_peraturan('DRAF', 'tolak')
        tidak_sah_peralihan = 'TIADA_RALAT'
    except KegagalanPelaksanaan as exc:
        tidak_sah_peralihan = exc.kod
    tambah('v14.kitar_hayat.haram_peralihan_disekat', tidak_sah_peralihan == 'KITAR_HAYAT_STATUS_TIDAK_SEPADAN', tidak_sah_peralihan)

    matriks = yaml.safe_load((AKAR / '00_KAWALAN/MATRIKS_SYARAT_MUTU.yaml').read_text(encoding="utf-8"))
    wajib_proses = {'PROJEK_PENGAMBILAN', 'WATAK_KANON', 'PLOT_RINGKAS', 'PLOT_TERPERINCI', 'RANCANGAN_ADEGAN', 'RANCANGAN_KEINTIMAN', 'KONTEKS_PENYUSUNAN', 'ARAHAN_SUSUN', 'MODEL_RESPONS_IMPORT', 'SEGMEN_PROSA', 'SEGMEN_PENYUSUNAN', 'MELAYU_JAMINAN_MUTU', 'KESINAMBUNGAN_JAMINAN_MUTU', 'GAYA_JAMINAN_MUTU', 'EDITORIAL_TAMPALAN', 'KELULUSAN_KUNCI', 'KITAR_HAYAT_ARTIFAK', 'PERUBAHAN_KEADAAN_LAKSANAKAN', 'MANUSKRIP_SUSUN', 'KELUARAN_VERSI'}
    tambah('v14.mutu.liputan', wajib_proses <= set(matriks['proses']), sorted(wajib_proses - set(matriks['proses'])))
    return senarai_hasil
