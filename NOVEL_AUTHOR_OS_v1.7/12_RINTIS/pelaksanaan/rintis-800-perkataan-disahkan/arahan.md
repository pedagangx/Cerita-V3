# Arahan penulisan Sistem Pengarang Novel versi 1.5

Anda menerima satu tugas dengan skop terhad. Patuhi dasar penyedia model. Respons anda ialah cadangan yang perlu diperiksa dan diluluskan oleh pengarang. Jika maklumat yang diperlukan belum diketahui, rekodkannya dalam medan ketidakpastian. Tulis dalam bahasa Melayu Malaysia dan kekalkan ejaan medan yang diberikan.

## Tugas

```yaml
id_tugas: RINTIS-ADEGAN-001-SEG-001
operasi: OLAH_PROSA_SEGMEN
bahasa: ms-MY
id_bab: CH01
urutan_bab: 1
id_adegan: SC01
urutan_adegan: 1
id_kontrak_adegan_sumber: RINTIS-ADEGAN-KONTRAK-001
arahan_kerja: Tulis satu segmen pembukaan ringkas dalam Bahasa Melayu baku dengan
  dialog semula jadi. Jangan tambah fakta di luar konteks.
```

## Peraturan yang wajib dipatuhi

- Narator menggunakan Bahasa Melayu baku; kedua-dua watak menggunakan Bahasa Melayu.
- Elakkan penceritaan katalog, penerangan latar panjang dan pengakuan emosi langsung.
- Resit mesti kekal di bawah tangan Maya sehingga detik terakhir.
- Jangan mereka-reka fakta kanon yang belum dimuktamadkan.
- Rekodkan cadangan perubahan keadaan secara berasingan daripada prosa.
- Patuhi had keluaran dan gunakan unit yang telah ditetapkan.
- Patuhi dasar penyedia yang dipilih serta semua kawalan yang ditetapkannya.

## Sumber konteks

## SUMBER RUJUKAN: 00_KAWALAN/DAFTAR_LALUAN.yaml
Keutamaan: WAJIB_P0 | Pemilihan: YAML_LALUAN:LALUAN-RINTIS-PERCUBAAN | SHA256: 694c6d70f5a7286679cdc0e4a659a0c7349dff6f897a5d63d343e9461b730275

```teks
id_laluan: LALUAN-RINTIS-PERCUBAAN
laluan:
  enjin: 04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml
  id_laluan: LALUAN-RINTIS-PERCUBAAN
  keterangan: Sediakan tugas rintis dengan skop dan had yang jelas untuk model luaran. Hasil rintis berada di luar kanon novel.
  masukan_bersyarat:
  - apabila: bahasa_ms
    laluan_fail: 06_BAHAN_RUJUKAN/BAHASA/PANDUAN_NARATIF_BAHASA_MELAYU_BAKU_DBP.md
  - apabila: dialog_hadir
    laluan_fail: 06_BAHAN_RUJUKAN/BAHASA/FUNGSI_DIALOG_DAN_GILIRAN_BERTUTUR.md
  - apabila: adegan_ialah_intim
    laluan_fail: 03_GAYA/BATAS_GAYA_ADEGAN_INTIM.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 01_PROJEK/KONTRAK_NARATIF.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 02_KANON/PANDUAN_WATAK.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 02_KANON/TAKWIM_KRONOLOGI.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 02_KANON/PANDUAN_LOKASI.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 05_KEADAAN/REKOD_PETUNJUK_AWAL.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 03_GAYA/SUDUT_PANDANGAN_DAN_KALA.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 03_GAYA/CIRI_SUARA_PENCERITA.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 03_GAYA/IRAMA_DIALOG.yaml
  - apabila: rintis_berpandukan_projek
    laluan_fail: 03_GAYA/SISTEM_DERIA.yaml
  - apabila: dialog_dialek_kedah
    laluan_fail: 06_BAHAN_RUJUKAN/BAHASA/PROFIL_DIALEK/kedah.yaml
  memerlukan_pengesahan_pengguna: false
  mutasi: false
  pengesah:
  - 08_PENGESAH/02_SKEMA_DAN_METADATA.yaml
  - 08_PENGESAH/11_BAHASA_MELAYU_DAN_DIALOG.yaml
  - 08_PENGESAH/16_ASAL_USUL_DAN_KEMUTAKHIRAN.yaml
  syarat_wajib:
  - Hasil rintis berada di luar kanon.
  - Unit keluaran dinyatakan dengan jelas.
  urutan_bacaan_wajib:
  - 00_KAWALAN/PANDUAN_INDUK_SISTEM_PENGARANG.md
  - 00_KAWALAN/DASAR_KONTEKS.yaml
  - 00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml
  - 00_KAWALAN/ANTARA_MUKA_PENYESUAI_PENYEDIA.yaml
  - 01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml
  - 03_GAYA/LARAS_BAHASA.yaml
  - 04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml
  zon_keluaran: 12_RINTIS/pelaksanaan
```

## SUMBER RUJUKAN: 00_KAWALAN/PANDUAN_INDUK_SISTEM_PENGARANG.md
Keutamaan: WAJIB_P0 | Pemilihan: PENUH_MARKDOWN | SHA256: e09df39e698b7fd66d241f49e6bd9041b6282582e3acca922a1cd14d260ed461

```teks
# Panduan induk Sistem Pengarang Novel

Gunakan panduan ini untuk memilih laluan kerja, menyediakan bahan bagi model dan mengesahkan hasil. Spesifikasi penyediaan versi 1.5 dalam `00_KAWALAN/SPESIFIKASI_PERMULAAN_v1.5.md` menghuraikan binaan sistem. Spesifikasi versi 1.3 disimpan untuk menelusuri perubahan.

## 1. Keutamaan sumber

Ikut arahan semasa pengguna, kemudian kontrak projek yang diluluskan, kanon yang dikunci, keadaan yang diperoleh daripada kanon dan peristiwa, panduan gaya, bahan rujukan dan akhirnya kaedah anggaran enjin. Jika sumber bercanggah, rekodkan butir percanggahan dan minta keputusan pengarang. Tandakan status setiap fakta sama ada telah dimuktamadkan, diterbitkan daripada rekod lain, dicadangkan atau masih belum diketahui.

## 2. Urutan kerja

1. Cari pencetus dalam `INDEKS_PENCETUS.yaml` dan buka laluan yang sepadan dalam `DAFTAR_LALUAN.yaml`.
2. Semak semua syarat wajib sebelum memuatkan rujukan tambahan atau membina pilihan kreatif.
3. Baca fail wajib mengikut turutan yang ditetapkan. Sertakan fail bersyarat apabila syaratnya dipenuhi.
4. Sediakan pakej konteks. Rekodkan sumber, keadaan pada waktu cerita, unit ukuran dan had keluaran.
5. Jalankan enjin yang dinamakan. Hasilkan artifak mengikut skema dan catat cadangan perubahan keadaan secara berasingan.
6. Jalankan pengesah bagi laluan tersebut. Keputusan `GAGAL` menghalang kelulusan. Keputusan `AMARAN` memerlukan keputusan pengarang yang direkodkan.
7. Simpan hasil baharu di `07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN` dan tunggu kelulusan manusia.
8. Selepas kelulusan, rekodkan peristiwa serta perubahan keadaan dalam satu urus niaga. Sediakan rekod penguncian dan tandakan bahan bergantung yang perlu disemak semula.

## 3. Pemilihan konteks

Hadkan bahan bacaan kepada tugas semasa. Fakta yang belum diketahui kekal terbuka sehingga ada bukti atau keputusan pengarang. Bahan rujukan memperincikan latar dan meningkatkan ketepatan penceritaan. Apabila rujukan bercanggah dengan kanon atau kontrak kandungan, ikut keutamaan sumber.

Simpanan khas pengguna dikecualikan daripada carian, pengindeksan dan ringkasan biasa. Akses memerlukan arahan `/arkib.buka` bersama ID dokumen tertentu dalam permintaan semasa.

## 4. Keadaan dan masa cerita

Hitung umur daripada tarikh lahir dan waktu adegan mengikut jam induk. Setiap adegan mempunyai waktu mula dan tamat, tempoh, lokasi, sudut pandangan dan saluran yang membolehkan maklumat diketahui. Rekodkan peristiwa yang mengubah dunia cerita, tindakan watak, hubungan, ekonomi, pengetahuan, pakaian, keadaan tubuh, motif atau jalinan cerita. Watak di luar sudut pandangan turut mempunyai niat, kegiatan dan tempoh tindakan sendiri.

## 5. Kemunasabahan tindakan watak

Pertimbangkan kepercayaan, hasrat dan niat watak bersama-sama sumber, tekanan, hubungan, keadaan ekonomi, tubuh serta pengetahuannya. Gunakan skor kemunasabahan untuk mengenal pasti tindakan yang kurang meyakinkan. Tambah persediaan cerita atau ubah tindakan apabila perlu. Tindakan yang bercanggah dengan kebiasaan watak masih boleh diterima jika ada pencetus, pengorbanan dan akibat yang dapat diikuti oleh pembaca.

## 6. Syarat adegan intim dewasa

Periksa umur setiap watak pada waktu adegan, keupayaan membuat keputusan, persetujuan aktif bagi kegiatan tertentu dan kebebasan menarik balik persetujuan. Tolak paksaan, ugutan, eksploitasi kuasa dan kategori yang dilarang. Patuhi had mutlak. Apabila brek mencapai 4 atau lebih, atau terdapat isyarat berhenti, hentikan tindakan, pastikan keadaan watak dan kurangkan keamatan mengikut keperluan.

Panduan induk versi terdahulu menyebut sekurang-kurangnya **21 tahun**. Kontrak projek menyebut had umum **18 tahun** dan menetapkan **21 tahun** untuk tema tertentu. Hentikan tugas yang bergantung pada tafsiran bercanggah dan rujuk pengarang. Bezakan dorongan, respons tubuh, keinginan dan persetujuan. Diam atau reaksi fisiologi tidak membuktikan persetujuan.

Bagi setiap detik, semak kedudukan tubuh, ruang dan kebolehlaksanaan peralihan. Selepas adegan, rekodkan kesan emosi, perubahan hubungan, keadaan tubuh dan pakaian, risiko, pengetahuan baharu dan kesan jangka panjang.

## 7. Penggunaan formula

Rujuk `DAFTAR_FORMULA.yaml` untuk julat skor, wajaran, tafsiran dan peraturan bagi setiap formula. Gunakan skor untuk menyusun pilihan dan mengenal pasti kelemahan. Setiap adegan intim utama memerlukan fungsi dramatik, perubahan yang berkekalan, kaitan dengan petunjuk terdahulu dan akibat yang dapat dijejaki. Semua syarat kelayakan dan kelulusan pengarang tetap terpakai.

## 8. Kitar hayat dan penguncian

Artifak bermula sebagai draf. Draf boleh diserahkan untuk semakan dan dipulangkan. Artifak dalam semakan boleh ditolak atau diluluskan dan dikunci. Artifak yang ditolak boleh dibuka semula sebagai draf. Versi yang sudah diganti kekal tersedia untuk audit. Rekodkan pelaku, sebab dan resit bernilai cincangan bagi setiap peralihan. Rekod penguncian mengandungi ID dokumen, versi, nilai cincangan, penyemak, waktu dan senarai kebergantungan. Pembetulan pada versi terkunci memerlukan versi baharu.

## 9. Syarat menyelesaikan tugas

Sertakan metadata, asal usul, gambaran masukan, perkara yang belum pasti, laporan pengesah, cadangan perubahan keadaan, keputusan tertangguh dan zon penyimpanan. Daftarkan setiap fail sistem statik bersama kegunaan atau fail yang membacanya. Pastikan hasil yang dijana semasa pelaksanaan mempunyai pengenal tersendiri dan dapat ditelusuri melalui rekod sumber, rekod pelaksanaan atau rekod kitar hayat.

## 10. Bahasa dan dialog Malaysia

Pencerita menggunakan bahasa Melayu baku. Sebelum menulis dialog, tentukan penutur, pendengar, hubungan, tujuan ujaran, latar daerah dan bahasa yang dikuasai. Bina susunan ayat dan irama percakapan sebelum memilih penanda dialek. Negeri digunakan sebagai indeks. Biografi dan daerah sebenar watak membantu menentukan pertuturan. Pada kepekatan dialek 3 hingga 5, dapatkan semakan penutur jati. Jalankan pengesah bahasa dan dialog sebelum mengemukakan prosa untuk kelulusan.

## 11. Suara, ruang dan cuaca

Tentukan cap masa, zon waktu dan lokasi sebelum memilih musim, fasa cahaya matahari dan keadaan cuaca. Jejaki kesan hujan, angin dan cahaya pada permukaan, pakaian, perjalanan, pergerakan dan bunyi. Rekodkan suara asal watak, perubahan suara, jarak pendengar, bunyi latar dan kesan yang masih tinggal. Bezakan anggaran iklim daripada pemerhatian cuaca sebenar. Tentukan ciri suara daripada sumber tentang watak tersebut.

## 12. Makna tersirat dan bahasa kiasan

Kenal pasti ujaran luaran, tujuan awam dan peribadi, emosi yang dirasai dan diperlihatkan, pengetahuan setiap watak serta tafsiran pembaca dan pendengar. Semak perubahan yang berlaku selepas setiap detik cerita. Pilih metafora dan kiasan yang serasi dengan sudut pandangan, kemudian rekodkan imejan yang telah digunakan. Pilih pemerian atau penceritaan langsung mengikut fungsi dan rentak adegan. Persetujuan yang diperlukan mesti dinyatakan dengan jelas.

## 13. Pengolahan adegan

E0 hingga E5 menandakan had keterperincian. Tentukan sepuluh paksi pengolahan secara berasingan. Keamatan boleh meningkat, bertahan, menurun, berhenti atau disambung semula. Pencerita juga boleh beralih daripada sesuatu detik atau meredakan adegan. Jejaki keadaan suara, peralatan dan ruang. Penggunaan peralatan memerlukan maklumat asal usul, keadaan, kebersihan, kebenaran, persetujuan khusus dan pergerakan di lokasi. Utamakan isyarat berhenti, kesakitan, keraguan atau penarikan persetujuan.

## 14. Medan yang belum diputuskan

Sertakan soalan, pihak berkuasa membuat keputusan, medan sasaran dan laluan yang terhalang bagi setiap perkara yang masih wajib diselesaikan. Ikut kaedah dalam `PADANAN_MEDAN_BELUM_DIPUTUSKAN.yaml`. Tunggu keputusan bagi maklumat kanon yang belum disahkan.

## 15. Jenis artifak dan penyusunan manuskrip

Semak `DAFTAR_JENIS_ARTIFAK.yaml` sebelum menghasilkan plot, kontrak bab atau adegan, rancangan adegan intim, prosa, hasil penyuntingan atau manuskrip. Penyusun manuskrip hanya menerima draf prosa dengan status diluluskan dan dikunci serta rekod penguncian yang sah. Ia menetapkan urutan bab dan adegan secara tekal, memeriksa hubungan dalam graf naratif dan menjana nilai cincangan bagi hasilnya. Semak kekurangan dan kemutakhiran bukti sebelum menyediakan versi keluaran.

## 16. Model luaran dan had respons

Gunakan ID dan versi tepat untuk memilih sumber. Patuhi dasar penyedia model dan jangan simpan maklumat pengesahan akaun. Respons luaran bermula sebagai draf yang belum disahkan. Jalankan penghurai, semakan skema, semakan syarat dan semakan bahasa sebelum meminta kelulusan manusia. Had aktif ialah 800 patah perkataan bagi keseluruhan respons, termasuk metadata. Gunakan kapsul sambungan untuk meneruskan adegan yang dipecahkan kepada beberapa segmen. Profil aksara dan token mempunyai unit serta syaratnya sendiri.

## 17. Rekod konteks dan lebihan muatan

Bagi setiap pelaksanaan, senaraikan fail, versi, nilai cincangan, bahagian yang dipilih, bahan yang diketepikan, halangan dan ukuran konteks. Muatkan artifak mengikut ID serta versi. Jika bahan melebihi had, kurangkan lapisan pilihan mengikut dasar yang ditetapkan. Hentikan tugasan apabila bahan wajib masih tidak muat. Elakkan pemotongan senyap.

## 18. Pengesahan dan urus niaga

Periksa laluan laporan, nilai cincangan masukan, tandatangan laporan dan padanannya dengan subjek semasa. Pembetulan bahasa mesti mengekalkan plot, kanon dan bahagian dialog terkawal. Sahkan nilai cincangan asas, jalankan simulasi, periksa token kelulusan, catat urus niaga dan laksanakan perubahan yang diluluskan. Jika pelaksanaan terhenti, gunakan jurnal untuk memulihkan keadaan setakat yang dapat disahkan. Model luaran mengemukakan cadangan melalui draf.
```

## SUMBER RUJUKAN: 00_KAWALAN/DASAR_KONTEKS.yaml
Keutamaan: WAJIB_P0 | Pemilihan: PENUH_PADAT_YAML | SHA256: 801591334ba5232f91f460c490c9f1d30b7497adef4cbab3eed433d554e1065d

```teks
dasar_direktori:
  artifak_direktori: VERSI_KEHENDAKI_TEPAT_DOKUMEN_ID_DAN
  simpanan_khas: PENGGUNA_TERANG_SAHAJA
had:
  maksimum_dipilih_rujukan_aksara: 8000
  maksimum_tidak_dipilih_markdown_aksara: 12000
  mutlak_pakej_aksara: 120000
  wajib_keluaran_simpanan: true
id_dasar: KONTEKS-DASAR-1
jangan_sekali_kali_jatuh:
- peraturan keselamatan dan kelayakan dewasa yang sedang berkuat kuasa
- tugas semasa dan kontrak keluaran
- kontrak yang khusus bagi adegan tersebut
- keadaan semasa watak dan hubungannya
- kronologi penting dan pengetahuan watak yang menjadi pusat sudut pandangan
- dasar bahasa
- bahagian teks yang dilindungi
lapisan:
  L0_SYARAT_TETAP:
    boleh_digugurkan: false
    keutamaan: 0
  L1_PROJEK:
    boleh_digugurkan: false
    keutamaan: 1
  L2_CERITA_TETINGKAP:
    boleh_digugurkan: false
    keutamaan: 2
  L3_ADEGAN_KAPSUL:
    boleh_digugurkan: false
    keutamaan: 3
  L4_TUGAS_RUJUKAN:
    boleh_digugurkan: true
    keutamaan: 4
  L5_CONTOH:
    boleh_digugurkan: true
    keutamaan: 5
medan_keutamaan:
  P1_KEBERGANTUNGAN:
    boleh_digugurkan: false
  P2_KETONJOLAN:
    boleh_digugurkan: true
  P3_PADA_TUNTUTAN:
    muat_sahaja_apabila_terang: true
  P4_ARKIB_PENGGUNA_SAHAJA:
    muat_sahaja_apabila_terang: true
    semantik_cari: false
  WAJIB_P0:
    boleh_digugurkan: false
melebihi_had_urutan:
- JATUH_L5_CONTOH
- JATUH_RENDAH_KETONJOLAN_P3
- JATUH_RENDAH_KETONJOLAN_P2
- KEHENDAKI_RUJUKAN_PEMILIH
- BERPECAH_OLEH_DETIK
- GAGAL_KONTEKS_MELEBIHI_HAD
prinsip:
  induk_ialah_penghala_tidak_gudang: true
  semantik_capaian_semula_peranan: SANDARAN_SAHAJA
  senyap_pemotongan: DILARANG
  tepat_artifak_penyelesaian: true
  tersedia_data_ialah_tidak_aktif_konteks: true
versi: 1.5.0
```

## SUMBER RUJUKAN: 00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml
Keutamaan: WAJIB_P0 | Pemilihan: PENUH_PADAT_YAML | SHA256: ed38ebd606d570761ac1fb11f19fb00dbd3fbe0233b50a8cae615d6ba5d496e3

```teks
dasar_tidak_diketahui_penyedia: PROFIL_KEHENDAKI_TERANG
id_daftar: MODEL-KEUPAYAAN-PROFIL-1
profil:
  LUARAN_MANUAL_800_AKSARA:
    berstruktur_keluaran: TEKS_PADAT_BERPENANDA
    dasar_peraturan: Dasar penyedia mesti membenarkan tugas yang diminta. Patuhi kawalan penyedia.
    fail_lampiran_disokong: TIDAK_DIKETAHUI
    had_konteks:
      ketat: false
      unit: TOKEN
    id_model: PENGGUNA_DIPILIH
    id_penyesuai: MANUAL_FAIL_PERTUKARAN
    ketersediaan: TIDAK_AKTIF_KEBOLEHALIHAN_SAHAJA
    pembahagian:
      bilangan_perenggan_bertindih: 2
      respons_mod: PADAT_PROSA_DAN_KAPSUL
      sempadan: DETIK
    penyedia: ENJIN_PENGGUNA_DIPILIH_LUARAN
    peruntukan_keluaran:
      melebihi_had_tindakan: TOLAK_DAN_CUBA_SEMULA
      nilai_had_mutlak: 800
      optimum_nilai: 800
      sambungan_sasaran: 200
      sasaran_prosa: 600
      skop: KESELURUHAN_RESPONS
      unit: AKSARA
    sistem_peranan_disokong: TIDAK_DIKETAHUI
  LUARAN_MANUAL_800_PERKATAAN:
    berstruktur_keluaran: YAML_DITANDAKAN_BLOK
    dasar_peraturan: Dasar penyedia mesti membenarkan tugas yang diminta. Patuhi kawalan penyedia.
    fail_lampiran_disokong: TIDAK_DIKETAHUI
    had_konteks:
      ketat: false
      unit: TOKEN
    id_model: PENGGUNA_DIPILIH
    id_penyesuai: MANUAL_FAIL_PERTUKARAN
    ketersediaan: AKTIF_PENGHASILAN
    pembahagian:
      bilangan_perenggan_bertindih: 2
      respons_mod: DIGABUNGKAN_YAML
      sempadan: DETIK
    penyedia: ENJIN_PENGGUNA_DIPILIH_LUARAN
    peruntukan_keluaran:
      melebihi_had_tindakan: TOLAK_DAN_CUBA_SEMULA
      nilai_had_mutlak: 800
      optimum_nilai: 800
      sambungan_sasaran: 120
      sasaran_prosa: 680
      skop: KESELURUHAN_RESPONS
      unit: PERKATAAN
    sistem_peranan_disokong: TIDAK_DIKETAHUI
  LUARAN_MANUAL_800_TOKEN:
    berstruktur_keluaran: YAML_DITANDAKAN_BLOK
    dasar_peraturan: Penguatkuasaan had token yang tepat memerlukan pembahagi token penyedia.
    fail_lampiran_disokong: TIDAK_DIKETAHUI
    had_konteks:
      ketat: false
      unit: TOKEN
    id_model: PENGGUNA_DIPILIH
    id_penyesuai: MANUAL_FAIL_PERTUKARAN
    ketersediaan: TIDAK_AKTIF_KEBOLEHALIHAN_SAHAJA
    pembahagi_token: WAJIB_PENYEDIA_PADANAN
    pembahagian:
      bilangan_perenggan_bertindih: 2
      respons_mod: DIGABUNGKAN_YAML
      sempadan: DETIK
    penyedia: ENJIN_PENGGUNA_DIPILIH_LUARAN
    peruntukan_keluaran:
      melebihi_had_tindakan: TOLAK_DAN_CUBA_SEMULA
      nilai_had_mutlak: 800
      optimum_nilai: 800
      sambungan_sasaran: 150
      sasaran_prosa: 650
      skop: KESELURUHAN_RESPONS
      unit: TOKEN
    sistem_peranan_disokong: TIDAK_DIKETAHUI
versi: 1.5.0
```

## SUMBER RUJUKAN: 00_KAWALAN/ANTARA_MUKA_PENYESUAI_PENYEDIA.yaml
Keutamaan: WAJIB_P0 | Pemilihan: PENUH_PADAT_YAML | SHA256: f5065bb581242d6a0df9b4ee9d210903eea931e040af3a88dcd74e52c5640aeb

```teks
dilaksanakan_penyesuai:
  MANUAL_FAIL_PERTUKARAN:
    boleh_dilaksanakan: 11_ALAT/penyesuai_luaran_manual.py
    keterangan: Sediakan fail arahan mudah alih dan import fail respons yang dibekalkan oleh pengguna.
    rangkaian_akses: false
id_antara_muka: PENYEDIA-PENYESUAI-1
larangan:
- memintas_dasar_penyedia
- mengambil_maklumat_pengesahan_akaun
- memotong_konteks_tanpa_pemberitahuan
- menulis_terus_ke_dalam_kanon
- menerima_dakwaan_model_sebagai_bukti_pengesahan
permintaan_kontrak:
  wajib:
  - id_tugas
  - konteks_pakej_laluan_fail
  - arahan_laluan_fail
  - id_profil_keupayaan
respons_kontrak:
  percaya: DRAF_BELUM_DISAHKAN
  wajib_pemprosesan:
  - simpan_nilai_cincangan_respons_asal
  - kuatkuasakan_had_mengikut_unit_yang_dinyatakan
  - huraikan_respons_mengikut_format_yang_disokong
  - sahkan_semua_medan_wajib
  - simpan_hanya_dalam_zon_draf
  - rekodkan_titik_semak
versi: 1.5.0
wajib_keupayaan:
- id_penyesuai
- id_profil_keupayaan
- sediakan_permintaan
- terima_respons
- rekod_jejak
- menguatkuasakan_keluaran_peruntukan
- dasar_semakan_awal
```

## SUMBER RUJUKAN: 01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml
Keutamaan: WAJIB_P0 | Pemilihan: PENUH_PADAT_YAML | SHA256: 9312069778ef596573ace7ce37b92b006805d8bcd4f28f5a7d2dc787f43bb8e6

```teks
had_pengarang_dilaporkan:
  keterangan_unit_asal: 800 patah perkataan
  nilai: 800
  status_tafsiran: DISELESAIKAN_OLEH_PENGARANG
  unit: PERKATAAN
id_profil: PROJEK-MODEL-PELAKSANAAN-1
pengendalian_respons:
  dakwaan_pengesahan_oleh_model_mempunyai_kuasa: false
  destinasi_import: 07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN
  melebihi_had: TOLAK_DAN_CUBA_SEMULA
  respons_asal_dianggap_kanon: false
  respons_asal_disimpan: true
peraturan:
- Profil penghasilan aktif menetapkan had mutlak 800 patah perkataan bagi keseluruhan respons.
- LUARAN_MANUAL_800_AKSARA disediakan sebagai profil kebolehalihan yang tidak aktif.
- Peralihan kepada profil sandaran memerlukan pemilihan yang nyata.
- Jangan tukar unit perkataan kepada aksara tanpa menyatakannya.
- Profil TOKEN memerlukan pembahagi token yang sepadan dengan penyedia.
- Tamatkan setiap segmen pada penghujung sesuatu detik cerita apabila keadaan mengizinkan.
- Sertakan kapsul sambungan serta dua perenggan yang bertindih sebagai rujukan bagi segmen seterusnya.
profil_aktif: LUARAN_MANUAL_800_PERKATAAN
profil_kebolehalihan_tidak_aktif:
- LUARAN_MANUAL_800_AKSARA
- LUARAN_MANUAL_800_TOKEN
versi_skema: 1.5.0
```

## SUMBER RUJUKAN: 03_GAYA/LARAS_BAHASA.yaml
Keutamaan: WAJIB_P0 | Pemilihan: PENUH_PADAT_YAML | SHA256: b8db4db0ddac15bf7f1b0dadc8bb08437ae7a3e5d8354b45a0fb2568eae79446

```teks
asas_tempatan: ms-MY
dialog:
  bahasa_percakapan_dibenarkan: true
  fonetik_ejaan: gunakan_seperlunya_pada_peringkat_akhir
  indeks_profil_dialek: 06_BAHAN_RUJUKAN/BAHASA/INDEKS_PROFIL_DIALEK.yaml
  kepekatan_lalai: 1
  kepekatan_yang_memerlukan_semakan_penutur_jati: 3
  perkataan_penggantian_penjanaan: DILARANG
elakkan:
- Percampuran bahasa Melayu dan bahasa Inggeris yang menyamaratakan pertuturan sesuatu kaum
- Gaya percakapan yang seragam bagi semua watak
- penanda dialek dalam setiap baris
- perbendaharaan kata dialek yang tidak disahkan
- Pencampuran dialek negeri tanpa alasan dalam cerita
id_dokumen: GAYA-BAHASA
kod_pertukaran:
  memerlukan:
  - Bahasa yang dikuasai oleh watak telah dikenal pasti.
  - Watak mempunyai sebab untuk beralih bahasa.
  - Ambil kira bahasa yang difahami oleh pendengar.
  mod: secara_semula_jadi
  rawak_penyisipan: DILARANG
kuasa_rujukan: PENGGUNA
normatif_senarai_sumber:
- Kamus Dewan Perdana/Kamus Dewan
- PRPM
- Tatabahasa Dewan
- Pedoman Umum Ejaan Bahasa Melayu
penceritaan:
  baku: Bahasa Melayu baku Malaysia
  dasar_inggeris_terjemahan_pinjaman: olah_semula_kecuali_jika_mencerminkan_suara_watak
  dbp_kepatuhan: true
  ejaan_bahasa_percakapan: HANYA_DALAM_WACANA_TIDAK_LANGSUNG_BEBAS_YANG_DIPERSETUJUI
  penggunaan_bentuk_bahasa_Indonesia: hanya_jika_sesuai_dengan_watak_atau_latar
  tidak_diketahui_butiran: TIDAK_DISAHKAN_BAHASA_BUTIRAN
status: AKTIF_LALAI
versi: 1.3.0
```

## SUMBER RUJUKAN: 04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: PENUH_PADAT_YAML | SHA256: d6c8991e2847c4c9ade35e60ac3f6edb84ea6a3b6761db2debcee4f4fcb67426

```teks
dasar_kegagalan: HENTI_REKOD_TEPAT_KERANA_TIADA_SENYAP_PILIHAN_SANDARAN
id_enjin: ENJIN-LUARAN-MASA-PELAKSANAAN
menghasilkan:
- artifak
- cadangan_perubahan
- asal_usul
- pengesah_permintaan
menulis_ke: 07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN
pengesah:
- 08_PENGESAH/02_SKEMA_DAN_METADATA.yaml
- 08_PENGESAH/03_KANON_DAN_KESINAMBUNGAN.yaml
- 08_PENGESAH/11_BAHASA_MELAYU_DAN_DIALOG.yaml
- 08_PENGESAH/16_ASAL_USUL_DAN_KEMUTAKHIRAN.yaml
proses:
- Cari artifak serta versi sumber yang tepat.
- Bina pakej konteks minimum berserta senarai sumbernya.
- Sediakan arahan yang boleh digunakan oleh penyedia berlainan dalam had yang ditetapkan.
- Tukar arahan dan respons melalui penyesuai yang dipilih.
- Huraikan respons dan kuatkuasakan had keluaran.
- Simpan segmen sebagai draf cadangan sahaja.
- Rekodkan titik semak dan pelaksanaan model.
- Ikat bukti mutu pada nilai cincangan subjek semasa.
- Pindahkan artifak hanya melalui peralihan status yang diaudit.
senarai_keluaran:
- pakej_konteks
- arahan_mudah_alih
- segmen_prosa
- rekod_pelaksanaan
senarai_masukan:
- 00_KAWALAN/DASAR_KONTEKS.yaml
- 00_KAWALAN/SKEMA_PAKEJ_KONTEKS.yaml
- 00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml
- 00_KAWALAN/ANTARA_MUKA_PENYESUAI_PENYEDIA.yaml
- 01_PROJEK/PROFIL_PELAKSANAAN_MODEL.yaml
- 05_KEADAAN/KEADAAN_TITIK_SEMAK_PELAKSANAAN.yaml
syarat_wajib:
- Laluan dan tugas telah ditetapkan.
- Nyatakan unit bagi had keluaran.
- Pastikan status pakej konteks ialah SEDIA sebelum menyusun arahan.
- Dasar penyedia membenarkan tugas yang diminta.
tugas_kelas: teras
tujuan: Sediakan tugas luaran dengan skop dan had jelas, import respons sebagai cadangan, dan pelihara kesinambungan antara
  titik semak.
versi: 1.4.0
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/BAHASA/PANDUAN_NARATIF_BAHASA_MELAYU_BAKU_DBP.md
Keutamaan: P2_KETONJOLAN | Pemilihan: TAJUK_MARKDOWN | SHA256: 696283bc3e73e774787951b293b3b80d21f1c0ed7ec1e4d0a25eb84f2d0ab29f

```teks
## Hierarki keputusan

1. Ikut arahan gaya pengarang dan kanon projek yang diluluskan.
2. Semak ejaan, makna, golongan kata dan penggunaan dalam *Kamus Dewan Perdana*, *Kamus Dewan* dan Pusat Rujukan Persuratan Melayu.
3. Rujuk *Tatabahasa Dewan* bagi pembentukan kata, frasa, klausa dan ayat.
4. Rujuk pedoman ejaan DBP bagi ejaan, tanda baca dan bentuk kata.
5. Semak ujaran setempat dalam glosari dialek DBP.
6. Semak kewajaran penggunaan semasa melalui korpus yang berwibawa serta keterangan penutur jati.

Jika sesuatu bentuk belum dapat disahkan, tandakan `TIDAK_DISAHKAN_BAHASA_BUTIRAN` dan rekodkan persoalannya.

## Pemisahan narator–dialog

- **Pencerita** menggunakan bahasa Melayu baku Malaysia.
- **Dialog langsung** boleh menggunakan laras percakapan, dialek atau peralihan bahasa berdasarkan profil suara watak.
- **Wacana tidak langsung bebas** boleh menyerap irama dan kosa kata watak secara terkawal. Nyatakan penggunaannya dalam kontrak adegan.
- **Surat, mesej dan bahan lain dalam dunia cerita** mencerminkan penulis bahan tersebut.

Tentukan niat penutur, hubungan dengan pendengar, emosi dan tanggapannya terhadap ujaran terdahulu sebelum memilih penanda dialek.

## Pemeriksaan baku minimum

Bezakan kata sendi nama `di` dan `ke` yang ditulis terpisah daripada imbuhan `di-` dan `ke-` yang dirangkaikan. Semak pengimbuhan, penggandaan, huruf besar, kata majmuk, kata pinjaman, tanda baca dan tanda petik dialog. Elakkan bentuk dari luar Malaysia atau terjemahan harfiah yang tidak sesuai dengan watak dan zaman. Pilih istilah tubuh, emosi serta deria mengikut sudut pandangan. Pastikan pembaca dapat mengenal pasti pelaku, rujukan kata ganti nama, lokasi dan urutan masa.
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/BAHASA/FUNGSI_DIALOG_DAN_GILIRAN_BERTUTUR.md
Keutamaan: P2_KETONJOLAN | Pemilihan: TAJUK_MARKDOWN | SHA256: 84835e9aa7b15c7c8351da7d4c6574681283733ef81959391d3f6eadbf200ce0

```teks
## Bentuk giliran

- **Pasangan ujaran.** Soalan mengundang jawapan, tawaran mengundang penerimaan atau penolakan, tuduhan mengundang pembelaan dan pertanyaan tentang keadaan seseorang mengundang tanggapan.
- **Pengelakan.** Penutur menjawab bahagian yang dirasakannya selamat sambil mengelakkan pokok persoalan.
- **Pembetulan.** Watak boleh membetulkan perkara yang disalah dengar, mengungkapkan semula maksud atau menarik balik kata-katanya.
- **Pertindihan dan gangguan.** Watak mungkin mencelah kerana desakan masa, kedudukan kuasa atau keakraban.
- **Elipsis.** Pendengar dapat memahami bahagian yang tidak disebut melalui konteks.
- **Diam atau gerak isyarat.** Kedua-duanya boleh menjadi satu giliran apabila tindakan itu mengubah pilihan pendengar.
- **Rujukan semula.** Watak mengulang kata atau imej terdahulu dengan makna baharu.

## Anti-mekanikal

Pelbagaikan ayat lengkap dan ujaran terputus. Ada soalan yang dijawab terus dan ada yang dielak. Gunakan nama, kata ganti, partikel dan ejaan dialek apabila diperlukan. Elakkan pengulangan fakta yang sudah diketahui kedua-dua watak. Bezakan panjang ayat, metafora dan kebiasaan beralih bahasa bagi setiap penutur. Selepas dua atau tiga pertukaran, semak sama ada kedudukan kuasa, emosi atau tujuan telah berubah.
```

## SUMBER RUJUKAN: KONTEKS_DALAM_PERMINTAAN
Keutamaan: WAJIB_P0 | Pemilihan: SELURUH_KANDUNGAN_PERMINTAAN | SHA256: 776f3e64f716307e8d7e1b5e38443c3b0d30a9554a4b25f8b1f6ab9ec326fc00

```teks
dialog_bahasa:
  dipilih: ms
  peraturan: Melayu + Melayu = Melayu
kontrak_adegan:
  cuaca: Hujan ringan di luar
  detik:
  - id_detik: B01
    ketegangan dan objek resit.: null
    tujuan: Tetapkan ruang
  - id_detik: B02
    tujuan: Idris tiba dan menguji tujuan Maya melalui dialog.
  - id_detik: B03
    tujuan: Idris menyebut tulisan di belakang resit dan mengubah imbangan maklumat.
  giliran: Idris mengenal pasti tulisan di belakang resit sebelum Maya sempat bertanya.
  keadaan_entri: Maya menunggu dengan resit lama di bawah tapak tangannya.
  keadaan_keluar: Maya sedar Idris sudah mengetahui tujuan pertemuan itu.
  lokasi: Kedai kopi hampir tutup
  masa: 1300
  objektif: Maya mahu tahu mengapa Idris menyimpan resit tersebut.
  pembangkang: Idris enggan menjawab secara terus.
projek:
  kala: lampau
  naratif_bahasa: Bahasa Melayu baku Malaysia
  sudut_pandangan: orang ketiga terbatas pada C01
  tajuk: Projek Tidak Kanon
senarai_watak:
  C01:
    bahasa:
    - ms
    matlamat: Mendapatkan penjelasan tanpa menunjukkan kegelisahan.
    nama: Maya
    rekaan: true
    suara: Ringkas, terkawal dan jarang menyebut perasaan secara langsung.
    umur_pada_adegan: 31
  C02:
    bahasa:
    - ms
    - en
    matlamat: Menangguhkan jawapan sehingga dia memahami niat Maya.
    nama: Idris
    rekaan: true
    suara: Tenang, menjawab dengan soalan apabila tertekan.
    umur_pada_adegan: 34
```


## Format respons dalam perkataan

Had bagi SELURUH respons, termasuk metadata, ialah 800 PERKATAAN. Peruntukkan sehingga 680 patah perkataan untuk prosa. Gunakan baki untuk kapsul sambungan dan metadata.
Tulis segmen 1 sahaja. Ikut urutan detik ['B01', 'B02', 'B03']. Berhenti apabila detik yang diminta selesai.
Pulangkan satu dokumen YAML di antara dua penanda di bawah. Kekalkan ejaan medan dan penanda. Tulis prosa serta isi medan dalam bahasa Melayu.

---MULA_RESPONS_SISTEM_PENGARANG---
artifak:
  id_dokumen: SEGMEN-PROSA-ID-UNIK
  tajuk: Tajuk ringkas
  jenis_artifak: SEGMEN_PROSA
  kandungan:
    id_bab: null
    urutan_bab: null
    id_adegan: null
    urutan_adegan: null
    id_kontrak_adegan_sumber: null
    indeks_segmen: 1
    senarai_id_detik: ['B01', 'B02', 'B03']
    segmen_terakhir: true
    segmen_prosa: |
      Tulis prosa di sini.
kapsul_sambungan:
  id_detik_terakhir: null
  permulaan_segmen_seterusnya: null
  kedudukan_dan_objek_aktif: []
  kesan_emosi_yang_berlarutan: []
  tindakan_belum_selesai: []
cadangan_perubahan: []
ketidakpastian: []
cadangan_penyuntingan: []
---TAMAT_RESPONS_SISTEM_PENGARANG---

