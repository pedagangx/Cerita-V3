#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
from datetime import date
import re
import yaml

AKAR = Path(__file__).resolve().parents[1]
DAFTAR = AKAR / '00_KAWALAN' / 'DAFTAR_FAIL.yaml'

AWALAN_PELAKSANAAN = (
    '07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/',
    '07_ARTIFAK/10_DALAM_SEMAKAN/',
    '07_ARTIFAK/20_DILULUSKAN_DAN_DIKUNCI/',
    '07_ARTIFAK/30_DIGANTI_ATAU_DITAMATKAN/',
    '07_ARTIFAK/90_SIMPANAN_KHAS_PENGGUNA/',
    '09_REKOD/LAPORAN_PELAKSANAAN/',
    '09_REKOD/TRANSAKSI_V16/',
    '12_RINTIS/pelaksanaan/',
)


def masa_pelaksanaan_dijana(laluan_fail: str) -> bool:
    return laluan_fail.endswith('/BACA_DAHULU.md') is False and laluan_fail.startswith(AWALAN_PELAKSANAAN)


# Fail baru sengaja tidak dianggap berwayar sehingga penggunanya
# dinamakan di sini.  Ini mengekalkan registri pembangunan semula deterministik dan mencegah
# peraturan yatim piatu daripada dilemahkan semata-mata untuk membuat pas audit.
LALAI_METADATA = {
    '10_UJIAN/fixture_neutral_rc2.zip': ('UJIAN', 'SISTEM', ['10_UJIAN/uji_regresi_v16.py']),
    '03_GAYA/PANDUAN_PROSA_V170.md': ('GAYA', 'SISTEM', ['11_ALAT/penyusun_arahan.py', '00_KAWALAN/PROFIL_BACAAN_TUGAS_V16.yaml']),
    '05_KEADAAN/JAM_INDUK.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/LEJAR_PERISTIWA.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/LEJAR_ASAL_USUL_KONTEKS.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/KEADAAN_TITIK_SEMAK_PELAKSANAAN.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/DAFTAR_PERISTIWA_DICADANGKAN.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/MEMORI_EPISOD.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/KEADAAN_HUBUNGAN.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/KEADAAN_EKONOMI.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/ASAS_KEADAAN.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '02_KANON/TAKWIM_DUNIA.yaml': ('KANON', 'KANON', ['04_ENJIN/02_ENJIN_MASA_DAN_DUNIA_CERITA.yaml']),
    '05_KEADAAN/TAKWIM.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/KEADAAN_DUNIA.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '05_KEADAAN/REKOD_PETUNJUK_AWAL.yaml': ('KEADAAN', 'PROJEK', ['00_KAWALAN/SKEMA_KEADAAN.yaml']),
    '02_KANON/PERINGKAT_HUBUNGAN.yaml': ('KANON', 'KANON', ['02_KANON/TANGGA_KEINTIMAN.yaml']),
    '02_KANON/TANGGA_PSIKOLOGI.yaml': ('KANON', 'KANON', ['02_KANON/TANGGA_KEINTIMAN.yaml']),
    '02_KANON/KOSA_DWIMAKNA_INTIM.yaml': ('KANON', 'KANON', ['02_KANON/TANGGA_KEINTIMAN.yaml']),
    '02_KANON/SKEMA_LEJAR_FIZIKAL.yaml': ('KANON', 'KANON', ['02_KANON/TANGGA_KEINTIMAN.yaml']),
    '02_KANON/MATRIKS_PENGETAHUAN_BERFASA.yaml': ('KANON', 'KANON', ['05_KEADAAN/MATRIKS_PENGETAHUAN.yaml']),
    '02_KANON/ATURAN_PENUTUP_BAB.yaml': ('KANON', 'KANON', ['03_GAYA/PANDUAN_PROSA_V170.md']),
    '02_KANON/ATURAN_TAHAP_PANAS.yaml': ('KANON', 'KANON', ['01_PROJEK/KONTRAK_NARATIF.yaml']),
    '02_KANON/RENTETAN_KEJANGGALAN.yaml': ('KANON', 'KANON', ['03_GAYA/PANDUAN_PROSA_V170.md']),
    '02_KANON/PANDUAN_LOKASI/BANDAR_JITRA/TAMAN_BERSATU/LOK-027_rumah_megat_dan_faridah_taman_bersatu.yaml': ('KANON', 'KANON', ['02_KANON/PANDUAN_LOKASI.yaml']),
    '02_KANON/KOSA_KAMPUNG_1996.yaml': ('KANON', 'KANON', ['02_KANON/KOSA_DWIMAKNA_INTIM.yaml']),
    '02_KANON/JENIS_BAB.yaml': ('KANON', 'KANON', ['02_KANON/ATURAN_PENUTUP_BAB.yaml']),
    '10_UJIAN/uji_yaml_sah.py': ('UJIAN', 'SISTEM', ['02_KANON/JENIS_BAB.yaml']),
    '10_UJIAN/uji_rutin_pelaku.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '10_UJIAN/uji_satu_rumah.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_EKONOMI_DAN_KELAS_SOSIAL.yaml']),
    '10_UJIAN/uji_status_berfasa.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/KANUN_ILMU.yaml': ('KANON', 'KANON', ['02_KANON/TAKWIM_KRONOLOGI.yaml']),
    '11_ALAT/alat_arkib.py': ('ALAT', 'SISTEM', ['11_ALAT/storan_berjurnal.py']),
    '10_UJIAN/uji_dosier_bersih.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '10_UJIAN/uji_ilmu_seragam.py': ('UJIAN', 'SISTEM', ['02_KANON/KANUN_ILMU.yaml']),
    '07_ARTIFAK/_ARKIB/2026-12-12/KANUN-EKONOMI-T14-TIGA-DOMAIN_v0.0.2.yaml': ('ARKIB', 'ARKIB', ['07_ARTIFAK/_ARKIB/2026-12-12/SEBAB.md']),
    '07_ARTIFAK/_ARKIB/2026-12-12/SEBAB.md': ('ARKIB', 'ARKIB', ['07_ARTIFAK/_ARKIB/2026-12-12/SEBAB.md']),
    '07_ARTIFAK/_ARKIB/2026-12-12/TAKWIM-DUNIA-DRAF-v002.yaml': ('ARKIB', 'ARKIB', ['07_ARTIFAK/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/CADANGAN-T20-INSIDEN-CHEKHOV.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/JADUAL-EKONOMI-DAN-LUKA.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/KEPUTUSAN-TAKWIM-PILIHAN.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/LAPORAN_DISEMBER-PENUNGGU-003.yaml': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/LEMBARAN-SEMAKAN-A28.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/PEMBETULAN-EKONOMI-PINDAAN-2.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/PEMBETULAN-EKONOMI-PINDAAN-3.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/PEMBETULAN-EKONOMI-UNTUK-KELULUSAN.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/PILIHAN-KITAR-DAN-RUTIN.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/PILIHAN-LUKA-BATIN.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/PILIHAN-T14-TIGA-DOMAIN.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/SEBAB.md': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '09_REKOD/_ARKIB/2026-12-12/WP0_SEMAKAN_TANDA.yaml': ('ARKIB', 'ARKIB', ['09_REKOD/_ARKIB/2026-12-12/SEBAB.md']),
    '10_UJIAN/uji_domain_ekonomi.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_EKONOMI_DAN_KELAS_SOSIAL.yaml']),
    '10_UJIAN/uji_pilihan_takwim.py': ('UJIAN', 'SISTEM', ['11_ALAT/pilihan_takwim.py']),
    '10_UJIAN/uji_takwim_dunia.py': ('UJIAN', 'SISTEM', ['02_KANON/TAKWIM_DUNIA.yaml']),
    '10_UJIAN/uji_geometri_lokasi.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml']),
    '10_UJIAN/uji_prop_chekhov.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml']),
    '10_UJIAN/_ekonomi_london_lama.py': ('UJIAN', 'SISTEM', ['10_UJIAN/uji_ekonomi_gbp_blok.py']),
    '10_UJIAN/uji_ekonomi_gbp_blok.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '10_UJIAN/uji_ekonomi_rumah.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '10_UJIAN/uji_nasab.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/PETA_NASAB.md': ('KANON', 'KANON', ['02_KANON/PETA_HUBUNGAN_KELUARGA.yaml']),
    '10_UJIAN/uji_vokal_beza.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '10_UJIAN/uji_pembeza.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ATURAN_HORMAT.yaml': ('KANON', 'KANON', ['02_KANON/PANDUAN_WATAK.yaml', '10_UJIAN/uji_hormat.py']),
    '10_UJIAN/uji_bekal_london_kiraan.py': ('UJIAN', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '10_UJIAN/jalankan_guard.py': ('UJIAN', 'SISTEM', ['10_UJIAN/jalankan_ujian.py']),
    '10_UJIAN/uji_hormat.py': ('UJIAN', 'SISTEM', ['02_KANON/ATURAN_HORMAT.yaml']),
    '02_KANON/TANGGA_KEINTIMAN.yaml': ('KANON', 'KANON', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/KANON_TANGGA_NAZRI.md': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/KANON_SPONSOR_NAZRI.md': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '00_KAWALAN/MATRIKS_PANGGILAN.yaml': ('KAWALAN', 'KANON', ['02_KANON/PANDUAN_WATAK.yaml']),
    '00_KAWALAN/ALIAS_WATAK.yaml': ('KAWALAN', 'KANON', ['02_KANON/PANDUAN_WATAK.yaml']),
    '00_KAWALAN/ALIAS_ISTILAH_WP3.yaml': ('KAWALAN', 'SISTEM', ['00_KAWALAN/DAFTAR_FAIL.yaml']),
    '00_KAWALAN/ATURAN_PENGECUALIAN_CARIAN.yaml': ('KAWALAN', 'SISTEM', ['00_KAWALAN/DAFTAR_FAIL.yaml']),
    '00_KAWALAN/SPESIFIKASI_PERMULAAN_v1.5.md': ('DOKUMENTASI', 'SISTEM', ['08_PENGESAH/sahkan_sistem.py']),
    '09_REKOD/SEJARAH/KEPUTUSAN_PENGARANG_SEJARAH.yaml': ('ARKIB', 'PENGGUNA', ['01_PROJEK/KEPUTUSAN_PENGARANG.yaml']),
    '09_REKOD/SEJARAH/BACA_DAHULU.md': ('REKOD', 'REKOD', ['00_KAWALAN/DAFTAR_FAIL.yaml']),
    '09_REKOD/SEJARAH/DISEMBER-RESTART-109.yaml': ('REKOD', 'PROJEK', ['11_ALAT/kitar_hayat_artifak.py']),
    '09_REKOD/SEJARAH/MANIFEST_SHA256_SEJARAH-1.6-RC2.json': ('REKOD', 'PROJEK', ['11_ALAT/kitar_hayat_artifak.py']),
    '02_KANON/ARC_WATAK/ARC-001.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-002.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-003.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-004.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-005.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-006.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-007.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-008.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-009.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-010.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-012.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-015.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-021.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-023.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-032.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '02_KANON/ARC_WATAK/ARC-033.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '01_PROJEK/NOTA_KERJA_LIMA_BAHAGIAN.yaml': ('PROJEK', 'PROJEK', ['01_PROJEK/KONTRAK_KANDUNGAN.yaml']),
    '02_KANON/ARC_WATAK/ARC-HABIBAH-NORMAH.yaml': ('KANON', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '09_REKOD/LAPORAN_WP10.yaml': ('REKOD', 'PROJEK', ['10_UJIAN/uji_negatif_wp10.py']),
    '08_PENGESAH/sahkan_identiti.py': ('PENGESAH', 'SISTEM', ['02_KANON/PANDUAN_WATAK.yaml']),
    '10_UJIAN/uji_negatif_wp10.py': ('UJIAN', 'SISTEM', ['sistem_pengarang.py']),
    '10_UJIAN/rintis_neutral_wp10.py': ('UJIAN', 'SISTEM', ['sistem_pengarang.py']),
    '11_ALAT/semak_klimaks.py': ('ALAT', 'SISTEM', ['00_KAWALAN/SKEMA_ARTIFAK/skema_rancangan_adegan_intim.yaml']),
    '10_UJIAN/uji_formula_klimaks.py': ('UJIAN', 'SISTEM', ['11_ALAT/semak_klimaks.py']),
    '10_UJIAN/uji_jadual_faridah.py': ('UJIAN', 'KANON', ['02_KANON/PANDUAN_WATAK/WATAK-033_FARIDAH.yaml']),
    '09_REKOD/SEJARAH/': ('REKOD', 'PROJEK', ['11_ALAT/kitar_hayat_artifak.py']),
    '09_REKOD/AUDIT-SILANG-2026-12-12.yaml': ('REKOD', 'SISTEM', ['08_PENGESAH/sahkan_sistem.py']),
    '10_UJIAN/uji_aritmetik_tarikh.py': ('UJIAN', 'SISTEM', ['10_UJIAN/uji_invarian.py']),
    '09_REKOD/LAPORAN-B-2026-12-12.yaml': ('REKOD', 'PROJEK', ['01_PROJEK/KONTRAK_NARATIF.yaml']),
    '09_REKOD/AUDIT-POLA-LOK-2026-12-12.yaml': ('REKOD', 'PROJEK', ['02_KANON/PANDUAN_LOKASI.yaml']),
    '09_REKOD/AUDIT-VENICE/PILIHAN-VA002-F2.md': ('REKOD', 'REKOD', ['09_REKOD/AUDIT-VENICE/LAPORAN-VA002-F2.md']),
    '09_REKOD/AUDIT-VENICE/LAPORAN-VA003-WAKIL-RINGKASAN.md': ('REKOD', 'REKOD', ['09_REKOD/AUDIT-VENICE/LAPORAN-VA002-F2.md']),
    '09_REKOD/AUDIT-VENICE/LAPORAN-VA002-F2.md': ('REKOD', 'REKOD', ['09_REKOD/AUDIT-VENICE/LAPORAN-VA002-F-SEMAK.md']),
    '09_REKOD/AUDIT-VENICE/LAPORAN-VA002-F-SEMAK.md': ('REKOD', 'REKOD', ['09_REKOD/AUDIT-SILANG-2026-12-12.yaml']),
    '09_REKOD/AUDIT-VENICE/KEPUTUSAN-TERTUNGGU-VA002-F.md': ('REKOD', 'REKOD', ['09_REKOD/AUDIT-VENICE/LAPORAN-VA002-F-SEMAK.md']),
    '09_REKOD/AUDIT-VENICE/LEMBARAN_WATAK_B1.md': ('REKOD', 'PROJEK', ['02_KANON/PANDUAN_WATAK.yaml']),
    '10_UJIAN/uji_v16_hidup.py': ('UJIAN', 'SISTEM', ['11_ALAT/kontrak_v16.py', '11_ALAT/adapter_v16.py']),
    '09_REKOD/AUDIT-VENICE/MESEJ-VENICE-AUDIT-SETARAF.yaml': ('REKOD', 'PROJEK', ['09_REKOD/AUDIT-VENICE/ARAHAN-AUDIT-SETARAF-2026-12-12.md']),
    '09_REKOD/AUDIT-VENICE/ARAHAN-AUDIT-SETARAF-2026-12-12.md': ('REKOD', 'PROJEK', ['09_REKOD/AUDIT-VENICE/LEMBARAN_WATAK_B1.md']),
    '09_REKOD/ANISAH-DILULUSKAN-2026-12-12.yaml': ('REKOD', 'PROJEK', ['02_KANON/PANDUAN_WATAK/WATAK-005_HABIBAH.yaml']),
    '09_REKOD/LAPORAN-G-005-G.yaml': ('REKOD', 'PROJEK', ['09_REKOD/LAPORAN-F-005-F.yaml']),
    '09_REKOD/LAPORAN-F-005-F.yaml': ('REKOD', 'PROJEK', ['09_REKOD/LAPORAN-B-005-F.yaml']),
    '09_REKOD/LAPORAN-B-005-F.yaml': ('REKOD', 'PROJEK', ['09_REKOD/LAPORAN-A-005-D.yaml']),
    '09_REKOD/LAPORAN-F10-V16-2026-12-12.yaml': ('REKOD', 'PROJEK', ['11_ALAT/kontrak_v16.py']),
    '09_REKOD/LAPORAN-A-005-D.yaml': ('REKOD', 'PROJEK', ['09_REKOD/AUDIT-POLA-LOK-2026-12-12.yaml']),
    '11_ALAT/pakej_adegan.py': ('MODUL_V16', 'SISTEM', ['11_ALAT/pembina_pakej_konteks.py']),
    '10_UJIAN/uji_pakej_adegan.py': ('UJIAN', 'SISTEM', ['11_ALAT/pakej_adegan.py']),
    '11_ALAT/penyelesai_keadaan.py': ('MODUL_V16', 'SISTEM', ['11_ALAT/bina_pakej_kanon.py', '10_UJIAN/uji_penyelesai_keadaan.py']),
    '10_UJIAN/uji_masa_lerai.py': ('UJIAN', 'SISTEM', ['11_ALAT/bina_pakej_kanon.py']),
    '10_UJIAN/uji_penyelesai_keadaan.py': ('UJIAN', 'SISTEM', ['11_ALAT/penyelesai_keadaan.py']),
    '10_UJIAN/GOLD_SET_MUTU.yaml': ('UJIAN', 'SISTEM', ['03_GAYA/PANDUAN_PROSA_V170.md']),
    '10_UJIAN/uji_umur_dosier.py': ('UJIAN', 'SISTEM', ['05_KEADAAN/KEADAAN_UMUR_DAN_PERINGKAT_KEHIDUPAN.yaml']),
    '10_UJIAN/uji_invarian.py': ('UJIAN', 'SISTEM', ['00_KAWALAN/DAFTAR_FAIL.yaml']),
    '00_KAWALAN/SKEMA_MANIFEST_SHA256.yaml': ('KAWALAN', 'SISTEM', ['10_UJIAN/uji_invarian.py']),
    '09_REKOD/semak_bahasa_bab09_v16.yaml': ('REKOD', 'PROJEK', ['11_ALAT/penyemak_bahasa_melayu.py']),
    '02_KANON/PETA_FASA_LOKASI.yaml': ('KANON', 'KANON', ['02_KANON/PANDUAN_NOVEL.yaml', '02_KANON/TAKWIM_KRONOLOGI.yaml']),
    '00_KAWALAN/SPESIFIKASI_PERMULAAN_v1.5.md': ('KAWALAN', 'SISTEM', ['00_KAWALAN/PANDUAN_INDUK_SISTEM_PENGARANG.md', 'BACA_DAHULU.md']),
    '00_KAWALAN/SKEMA_ARTIFAK/skema_segmen_prosa.yaml': ('KAWALAN', 'SISTEM', ['00_KAWALAN/DAFTAR_JENIS_ARTIFAK.yaml', '11_ALAT/penghurai_dan_pembaik_respons.py', '11_ALAT/penyusun_segmen.py']),
    '00_KAWALAN/SKEMA_LOKASI_V2.yaml': ('KAWALAN', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '11_ALAT/seragam_lokasi.py']),
    '09_REKOD/RANGKA/u01-perm.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u01.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u02-perm.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u03-perm.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u03.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u04-pakej.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u04-perm-pakej.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u04-perm.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u05-pakej.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u06-pakej-kanon.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u07-pakej-kanon.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u08-kanon.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u09-kanon.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u10-kanon.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u11-kanon.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u12-pakej.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u13-pakej.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u14-pakej.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u15-kanon.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u16-kanon.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '09_REKOD/RANGKA/u17-pakej.yaml': ('REKOD', 'PROJEK', ['11_ALAT/bina_pakej_kanon.py']),
    '02_KANON/_ARKIB/LOKASI/v1_2026-12-10/SEBAB.md': ('DOKUMENTASI', 'SISTEM', ['02_KANON/_ARKIB/BACA_DAHULU.md']),
    '00_KAWALAN/PAKEJ_KANON_ADEGAN.yaml': ('KAWALAN', 'SISTEM', ['11_ALAT/bina_pakej_kanon.py', '00_KAWALAN/PANDUAN_RANGKA_ADEGAN.md']),
    '11_ALAT/jana_gasting_alias.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '00_KAWALAN/SKEMA_LOKASI_V2.yaml']),
    '11_ALAT/bina_pakej_kanon.py': ('ALAT', 'SISTEM', ['00_KAWALAN/PAKEJ_KANON_ADEGAN.yaml', 'sistem_pengarang.py']),
    '11_ALAT/audit_lokasi.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '00_KAWALAN/SKEMA_LOKASI_V2.yaml']),
    '11_ALAT/lengkap_perabot.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '00_KAWALAN/SKEMA_LOKASI_V2.yaml']),
    '11_ALAT/migrasi_perabot.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '00_KAWALAN/SKEMA_LOKASI_V2.yaml']),
    '11_ALAT/migrasi_prop_intim.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '00_KAWALAN/SKEMA_LOKASI_V2.yaml']),
    '11_ALAT/migrasi_nota_lokasi.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml']),
    '11_ALAT/susun_medan_lokasi.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml']),
    '11_ALAT/gabung_prop.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '00_KAWALAN/SKEMA_LOKASI_V2.yaml']),
    '11_ALAT/kemas_intim_baki.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '00_KAWALAN/SKEMA_LOKASI_V2.yaml']),
    '11_ALAT/cadang_prop.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml']),
    '11_ALAT/ganti_rujuk_lokasi.py': ('ALAT', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml', '00_KAWALAN/SKEMA_LOKASI_V2.yaml']),
    '02_KANON/_ARKIB/BACA_DAHULU.md': ('DOKUMENTASI', 'SISTEM', ['02_KANON/PANDUAN_LOKASI.yaml']),
    '02_KANON/_ARKIB/LOKASI/gabung_2026-12-10/LOK-022_pasar_pagi_felda_jitra.yaml': ('ARKIB', 'KANON', ['02_KANON/_ARKIB/BACA_DAHULU.md']),
    '02_KANON/_ARKIB/LOKASI/gabung_2026-12-10/SEBAB.md': ('ARKIB', 'KANON', ['02_KANON/_ARKIB/BACA_DAHULU.md']),
    '00_KAWALAN/SKEMA_PAKEJ_KONTEKS.yaml': ('KAWALAN', 'SISTEM', ['11_ALAT/pembina_pakej_konteks.py', '11_ALAT/penyusun_arahan.py']),
    '00_KAWALAN/DASAR_KONTEKS.yaml': ('KAWALAN', 'SISTEM', ['11_ALAT/pembina_pakej_konteks.py']),
    '00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml': ('KAWALAN', 'SISTEM', ['01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml', '11_ALAT/pembina_pakej_konteks.py', '11_ALAT/penyusun_arahan.py', '11_ALAT/semak_rintis.py']),
    '00_KAWALAN/ANTARA_MUKA_PENYESUAI_PENYEDIA.yaml': ('KAWALAN', 'SISTEM', ['04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '11_ALAT/penyesuai_luaran_manual.py']),
    '00_KAWALAN/MATRIKS_SYARAT_MUTU.yaml': ('KAWALAN', 'SISTEM', ['04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '11_ALAT/pelaksana_audit_mutu.py']),
    '00_KAWALAN/PADANAN_SYARAT_PELAKSANAAN.yaml': ('KAWALAN', 'SISTEM', ['11_ALAT/penyemak_syarat_pelaksanaan.py']),
    '00_KAWALAN/KESERASIAN_SKEMA.yaml': ('KAWALAN', 'SISTEM', ['08_PENGESAH/sahkan_sistem.py', 'PERALIHAN_v1.3_KE_v1.4.md']),
    '01_PROJEK/SEMAKAN_PANGGILAN_WATAK.md': ('PROJEK', 'PROJEK', ['01_PROJEK/MAKLUMAT_YANG_DIPERLUKAN_DARIPADA_PENGARANG.yaml', 'BACA_DAHULU.md']),
    '01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml': ('PROJEK', 'PROJEK', ['11_ALAT/pembina_pakej_konteks.py', '11_ALAT/penyusun_arahan.py', '11_ALAT/semak_rintis.py']),
    '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml': ('ENJIN', 'SISTEM', ['00_KAWALAN/DAFTAR_LALUAN.yaml', 'BACA_DAHULU.md']),
    '05_KEADAAN/LEJAR_ASAL_USUL_KONTEKS.yaml': ('KEADAAN', 'PROJEK', ['11_ALAT/pembina_pakej_konteks.py', '11_ALAT/penyesuai_luaran_manual.py']),
    '05_KEADAAN/KEADAAN_TITIK_SEMAK_PELAKSANAAN.yaml': ('KEADAAN', 'PROJEK', ['11_ALAT/penyesuai_luaran_manual.py', '11_ALAT/penyusun_segmen.py']),
    '07_ARTIFAK/TEMPLAT_REKOD_AUDIT_MUTU.yaml': ('TEMPLAT_ARTIFAK', 'SISTEM', ['11_ALAT/pelaksana_audit_mutu.py']),
    '09_REKOD/REKOD_PELAKSANAAN_MODEL.yaml': ('REKOD', 'PROJEK', ['11_ALAT/penyesuai_luaran_manual.py']),
    '09_REKOD/LAPORAN_GUARD.yaml': ('REKOD', 'PROJEK', ['10_UJIAN/jalankan_guard.py']),
    '09_REKOD/JURNAL_URUS_NIAGA.yaml': ('REKOD', 'PROJEK', ['11_ALAT/pengurus_urus_niaga_perubahan.py']),
    '10_UJIAN/uji_pelaksanaan_v15.py': ('UJI', 'SISTEM', ['10_UJIAN/jalankan_ujian.py']),
    '10_UJIAN/uji_prop_pakej.py': ('UJI', 'SISTEM', ['11_ALAT/bina_pakej_kanon.py', '02_KANON/PANDUAN_LOKASI.yaml']),
    '11_ALAT/pencari_artifak.py': ('ALAT', 'SISTEM', ['11_ALAT/pembina_pakej_konteks.py', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/pilihan_takwim.py': ('ALAT', 'SISTEM', ['02_KANON/TAKWIM_DUNIA.yaml']),
    '11_ALAT/kitar_hayat_artifak.py': ('ALAT', 'SISTEM', ['00_KAWALAN/DASAR_KITAR_HAYAT.yaml', 'sistem_pengarang.py', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/pembina_pakej_konteks.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/pengurus_urus_niaga_perubahan.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/penyemak_bahasa_melayu.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/penyesuai_luaran_manual.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml']),
    '11_ALAT/semak_rintis.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/penyusun_arahan.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/pelaksana_audit_mutu.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/penghurai_dan_pembaik_respons.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/asas_pelaksanaan.py': ('ALAT', 'SISTEM', ['11_ALAT/pembina_pakej_konteks.py', '11_ALAT/penyusun_arahan.py', '11_ALAT/penghurai_dan_pembaik_respons.py', '11_ALAT/penyusun_segmen.py', '11_ALAT/pelaksana_audit_mutu.py', '11_ALAT/pengurus_urus_niaga_perubahan.py']),
    '11_ALAT/penyemak_syarat_pelaksanaan.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '11_ALAT/penyusun_segmen.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '12_RINTIS/PROJEK_RINTIS_MINIMUM/perakuan.yaml': ('RINTIS', 'PROJEK', ['11_ALAT/pelaksana_audit_mutu.py', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '12_RINTIS/PROJEK_RINTIS_MINIMUM/permintaan_konteks.yaml': ('RINTIS', 'PROJEK', ['11_ALAT/pembina_pakej_konteks.py', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '12_RINTIS/PROJEK_RINTIS_MINIMUM/contoh_respons.txt': ('RINTIS', 'PROJEK', ['11_ALAT/penghurai_dan_pembaik_respons.py', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '12_RINTIS/PROJEK_RINTIS_MINIMUM/keadaan_rintis.yaml': ('RINTIS', 'PROJEK', ['11_ALAT/semak_rintis.py', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '06_BAHAN_RUJUKAN/SENI_PENCERITAAN/chekhov-prop.md': ('BAHAN', 'PROJEK', ['02_KANON/ATURAN_PENUTUP_BAB.yaml']),
    '06_BAHAN_RUJUKAN/SENI_PENCERITAAN/khabar-kampung-semasa-b2.md': ('BAHAN', 'PROJEK', ['02_KANON/PETA_FASA_LOKASI.yaml']),
    '00_KAWALAN/INDEKS_TAJUK_KRAF_INTIM.md': ('KAWALAN', 'SISTEM', ['11_ALAT/pembina_pakej_konteks.py', '00_KAWALAN/DAFTAR_LALUAN.yaml', 'BACA_DAHULU.md']),
    '12_RINTIS/BACA_DAHULU.md': ('DOKUMENTASI', 'SISTEM', ['BACA_DAHULU.md', '10_UJIAN/uji_pelaksanaan_v15.py']),
    '09_REKOD/LAPORAN_PELAKSANAAN/BACA_DAHULU.md': ('DOKUMENTASI', 'SISTEM', ['11_ALAT/kitar_hayat_artifak.py', '11_ALAT/pelaksana_audit_mutu.py']),
    '11_ALAT/seragam_lokasi.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '02_KANON/PANDUAN_LOKASI.yaml']),
    '11_ALAT/jana_pelan_lantai.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '02_KANON/PANDUAN_LOKASI.yaml']),
    '11_ALAT/isi_pelan_bukan_felda.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '02_KANON/PANDUAN_LOKASI.yaml']),
    '11_ALAT/isi_pelan_awam.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '02_KANON/PANDUAN_LOKASI.yaml']),
    '11_ALAT/lengkap_lokasi.py': ('ALAT', 'SISTEM', ['sistem_pengarang.py', '02_KANON/PANDUAN_LOKASI.yaml']),
    '09_REKOD/LEJAR_KELULUSAN_DIGUNAKAN.yaml.bak': ('REKOD', 'PROJEK', ['09_REKOD/LEJAR_KELULUSAN_DIGUNAKAN.yaml']),
    'PERALIHAN_v1.3_KE_v1.4.md': ('DOKUMENTASI', 'SISTEM', ['BACA_DAHULU.md']),
    'REKOD_PEMBINAAN_DAN_UJIAN.md': ('DOKUMENTASI', 'SISTEM', ['BACA_DAHULU.md', 'STATUS_PELAKSANAAN.md']),
    'STATUS_PELAKSANAAN.md': ('DOKUMENTASI', 'SISTEM', ['BACA_DAHULU.md']),
}


def senarai_fail():
    laluan = []
    for calon in AKAR.rglob("*"):
        if not calon.is_file() or "__pycache__" in calon.parts or calon.suffix == ".pyc":
            continue
        laluan_fail = calon.relative_to(AKAR).as_posix()
        if not masa_pelaksanaan_dijana(laluan_fail):
            laluan.append(laluan_fail)
    return sorted(laluan)


def utama():
    wiring=yaml.safe_load((AKAR/'00_KAWALAN/DAFTAR_MODUL_V16.yaml').read_text())['pengguna_fail']
    for path,consumers in wiring.items():
        LALAI_METADATA[path]=('MODUL_V16','SISTEM',consumers)
    semasa = yaml.safe_load(DAFTAR.read_text(encoding="utf-8")) if DAFTAR.exists() else {'senarai_fail': []}
    oleh_laluan_fail = {butiran_2['laluan_fail']: butiran_2 for butiran_2 in semasa.get('senarai_fail', [])}
    dibina_semula = []
    for laluan_fail in senarai_fail():
        lama = oleh_laluan_fail.get(laluan_fail, {})
        lalai_kelas, lalai_kuasa_rujukan, lalai_pengguna_fail = LALAI_METADATA.get(
            laluan_fail, ('TIDAK_DIKELASKAN', 'TIDAK_DITUGASKAN', [])
        )
        # Fail watak individu: dirujuk oleh indeks watak (02_KANON/PANDUAN_WATAK.yaml),
        # yang pula dirujuk oleh enjin dan laluan.
        if laluan_fail.startswith('02_KANON/PANDUAN_WATAK/'):
            lalai_kelas, lalai_kuasa_rujukan = 'KANON', 'KANON'
            lalai_pengguna_fail = ['02_KANON/PANDUAN_WATAK.yaml']
        # Fail arkib kanon: disimpan untuk sejarah, bukan konteks lalai.
        if laluan_fail.startswith('02_KANON/_ARKIB/'):
            lalai_kelas, lalai_kuasa_rujukan = 'ARKIB', 'KANON'
            lalai_pengguna_fail = ['02_KANON/_ARKIB/BACA_DAHULU.md']
        # Fail lokasi individu: dirujuk oleh indeks lokasi (02_KANON/PANDUAN_LOKASI.yaml),
        # yang pula dirujuk oleh enjin dan laluan.
        if laluan_fail.startswith('02_KANON/PANDUAN_LOKASI/'):
            lalai_kelas, lalai_kuasa_rujukan = 'KANON', 'KANON'
            lalai_pengguna_fail = ['02_KANON/PANDUAN_LOKASI.yaml']
        # Rekod sejarah: fail naskhah lama. Dirujuk oleh indeks SEJARAH.
        if laluan_fail.startswith('09_REKOD/SEJARAH/'):
            lalai_kelas, lalai_kuasa_rujukan = 'ARKIB', 'REKOD'
            lalai_pengguna_fail = ['09_REKOD/SEJARAH/BACA_DAHULU.md']
        # Audit luaran: fail rujukan silang Venice. Dirujuk oleh indeks audit.
        if laluan_fail.startswith('09_REKOD/AUDIT-VENICE/'):
            lalai_kelas, lalai_kuasa_rujukan = 'REKOD', 'REKOD'
            lalai_pengguna_fail = ['09_REKOD/AUDIT-SILANG-2026-12-12.yaml']
        dibina_semula.append({
            'id_dokumen': lama.get('id_dokumen', 'FAIL-' + re.sub(r"[^A-Z0-9]+", "-", laluan_fail.upper()).strip("-")),
            'laluan_fail': laluan_fail,
            'kelas_kandungan': lama.get('kelas_kandungan', lalai_kelas),
            'kuasa_rujukan': lama.get('kuasa_rujukan', lalai_kuasa_rujukan),
            'kitar_hayat': lama.get('kitar_hayat', 'KONFIGURASI'),
            'dasar_bacaan': lama.get('dasar_bacaan', 'LALAI'),
            'boleh_diubah': lama.get('boleh_diubah', False),
            'dirujuk_oleh': sorted(set(lama.get('dirujuk_oleh') or []) | set(lalai_pengguna_fail)),
        })
    keluaran = {
        'id_daftar': semasa.get('id_daftar', 'FAIL-DAFTAR-1'),
        'versi': (AKAR/'VERSI').read_text().strip(),
        'masa_dijana': date.today().isoformat(),
        'dijana_oleh': '11_ALAT/bina_semula_daftar.py',
        'peraturan': semasa.get('peraturan', []),
        'senarai_fail': dibina_semula,
    }
    DAFTAR.write_text(yaml.safe_dump(keluaran, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
    baharu_anak_yatim = [butiran_2['laluan_fail'] for butiran_2 in dibina_semula if not butiran_2['dirujuk_oleh']]
    print(f"Didaftarkan {len(dibina_semula)} senarai fail; {len(baharu_anak_yatim)} memerlukan tugasan pengguna yang jelas.")
    for butiran_2 in baharu_anak_yatim: print(f"- {butiran_2}")
    return 1 if baharu_anak_yatim else 0


if __name__ == "__main__":
    raise SystemExit(utama())
