# Arahan penulisan Sistem Pengarang Novel versi 1.5

Anda menerima satu tugas dengan skop terhad. Patuhi dasar penyedia model. Respons anda ialah cadangan yang perlu diperiksa dan diluluskan oleh pengarang. Jika maklumat yang diperlukan belum diketahui, rekodkannya dalam medan ketidakpastian. Tulis dalam bahasa Melayu Malaysia dan kekalkan ejaan medan yang diberikan.

## Tugas

```yaml
id_tugas: UJI-NN-TUGAS-01
operasi: TULIS_SEGMEN_DRAF
bahasa: ms-MY
id_bab: BAB-UJI-01
urutan_bab: 1
id_adegan: UJI-NN-INTIM
urutan_adegan: 1
id_kontrak_adegan_sumber: null
tajuk: Ujian Enjin — Nazri × Naimah
arahan_kerja: 'Rumah Naimah di Jitra, malam, hujan baru berhenti. Salim keluar berjudi
  dan belum balik. Salina (9) sudah tidur di bilik belakang; bayi Naimah tidur di
  buaian dalam bilik utama. Nazri datang menghantar kuih dari Nek Odah. Naimah bersendirian,
  kesepian, dan peluk terima kasihnya berlarutan lebih lama daripada sepatutnya —
  dia yang memulakan, Nazri yang mengikut. Fokus kamera pada Naimah seolah dari mata
  Nazri. Wajib: elemen pakaian (baju kurung kapas, bra, kain), gerak tubuh, keadaan
  tubuh, deria (bau, bunyi, suhu, sentuhan), erangan/desahan, dialog intim. Adegan
  mesti bertukar posisi sekurang-kurangnya dua kali supaya klimaks Nazri tertangguh.
  Naimah klimaks berkali-kali. Klimaks Nazri ditangguhkan ke hujung.'
```

## Peraturan yang wajib dipatuhi

- Naratif orang ketiga. Ketika adegan intim, kamera fokus pada Naimah — dilihat seolah dari mata Nazri. Fikiran Nazri tidak dibuka.
- Semua watak fiksyen dan dewasa (Nazri 18, Naimah 28). Persetujuan aktif Naimah mesti jelas dalam prosa.
- Bahasa Melayu baku untuk narator; loghat Kedah dalam dialog (ejaan piawai DBP, tiada fonetik berlebihan).
- Nazri memanggil Naimah 'Kak Naimah'; Naimah memanggil Nazri 'Rie'.
- Wajib dimasukkan: elemen pakaian, gerak tubuh, keadaan tubuh, deria, erangan/desahan, dialog intim.
- Bertukar posisi sekurang-kurangnya dua kali. Naimah klimaks berkali-kali. Klimaks Nazri di hujung.
- Jangan ulang posisi/cara mula yang sudah dipakai dalam penyemak-adegan-intim.md.
- Kekalkan status draf. Tiada perubahan kanon.
- Jangan mereka-reka fakta kanon yang belum dimuktamadkan.
- Rekodkan cadangan perubahan keadaan secara berasingan daripada prosa.
- Patuhi had keluaran dan gunakan unit yang telah ditetapkan.
- Patuhi dasar penyedia yang dipilih serta semua kawalan yang ditetapkannya.

## Sumber konteks

## SUMBER RUJUKAN: 00_KAWALAN/DAFTAR_LALUAN.yaml
Keutamaan: WAJIB_P0 | Pemilihan: YAML_LALUAN:LALUAN-RINTIS-PERCUBAAN | SHA256: a7e79d6b6bfe94445e66de0eede0c4d83a913caf0718148fa1b7ea5d76c08482

```teks
id_laluan: LALUAN-RINTIS-PERCUBAAN
laluan:
  enjin: 04_ENJIN/23_ENJIN_PELAKSANAAN_LUARAN.yaml
  id_laluan: LALUAN-RINTIS-PERCUBAAN
  keterangan: Sediakan tugas rintis dengan skop dan had yang jelas untuk model luaran. Hasil rintis berada di luar kanon novel.
  masukan_bersyarat:
  - apabila: watak_diperlukan
    laluan_fail: 02_KANON/PANDUAN_WATAK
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
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/KOSA_KATA_DAN_LARAS_ADEGAN_INTIM.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/PANDUAN_BUSANA_FABRIK_DAN_AKSESORI.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/PANDUAN_SENTUHAN_GERAK_TUBUH_DAN_GERAK_HALUS.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/SUARA_DAN_KESELAMATAN_BUNYI_DALAM_ADEGAN_INTIM.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/TAHAP_PERKEMBANGAN_KEINTIMAN.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/formula-adegan-seks.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/sistem-klimaks.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/panduan-pakaian.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/panduan-deria-ruang.md
  - apabila: adegan_ialah_intim
    laluan_fail: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/penyemak-adegan-intim.md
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

## SUMBER RUJUKAN: 00_KAWALAN/INDEKS_PENCETUS.yaml
Keutamaan: WAJIB_P0 | Pemilihan: YAML_PENCETUS:/rintis.percubaan | SHA256: 569edfda6dfe3d231ef92b6bbbcba4a0c014ab7693f9c8f502003b5f8fa47d2b

```teks
padanan:
  contoh: /rintis.percubaan <permintaan_konteks.yaml>
  id_laluan: LALUAN-RINTIS-PERCUBAAN
pencetus: /rintis.percubaan
```

## SUMBER RUJUKAN: 00_KAWALAN/PANDUAN_INDUK_SISTEM_PENGARANG.md
Keutamaan: WAJIB_P0 | Pemilihan: TAJUK_MARKDOWN | SHA256: e09df39e698b7fd66d241f49e6bd9041b6282582e3acca922a1cd14d260ed461

```teks
## 1. Keutamaan sumber

Ikut arahan semasa pengguna, kemudian kontrak projek yang diluluskan, kanon yang dikunci, keadaan yang diperoleh daripada kanon dan peristiwa, panduan gaya, bahan rujukan dan akhirnya kaedah anggaran enjin. Jika sumber bercanggah, rekodkan butir percanggahan dan minta keputusan pengarang. Tandakan status setiap fakta sama ada telah dimuktamadkan, diterbitkan daripada rekod lain, dicadangkan atau masih belum diketahui.

## 3. Pemilihan konteks

Hadkan bahan bacaan kepada tugas semasa. Fakta yang belum diketahui kekal terbuka sehingga ada bukti atau keputusan pengarang. Bahan rujukan memperincikan latar dan meningkatkan ketepatan penceritaan. Apabila rujukan bercanggah dengan kanon atau kontrak kandungan, ikut keutamaan sumber.

Simpanan khas pengguna dikecualikan daripada carian, pengindeksan dan ringkasan biasa. Akses memerlukan arahan `/arkib.buka` bersama ID dokumen tertentu dalam permintaan semasa.

## 6. Syarat adegan intim dewasa

Periksa umur setiap watak pada waktu adegan, keupayaan membuat keputusan, persetujuan aktif bagi kegiatan tertentu dan kebebasan menarik balik persetujuan. Tolak paksaan, ugutan, eksploitasi kuasa dan kategori yang dilarang. Patuhi had mutlak. Apabila brek mencapai 4 atau lebih, atau terdapat isyarat berhenti, hentikan tindakan, pastikan keadaan watak dan kurangkan keamatan mengikut keperluan.

Panduan induk versi terdahulu menyebut sekurang-kurangnya **21 tahun**. Kontrak projek menyebut had umum **18 tahun** dan menetapkan **21 tahun** untuk tema tertentu. Hentikan tugas yang bergantung pada tafsiran bercanggah dan rujuk pengarang. Bezakan dorongan, respons tubuh, keinginan dan persetujuan. Diam atau reaksi fisiologi tidak membuktikan persetujuan.

Bagi setiap detik, semak kedudukan tubuh, ruang dan kebolehlaksanaan peralihan. Selepas adegan, rekodkan kesan emosi, perubahan hubungan, keadaan tubuh dan pakaian, risiko, pengetahuan baharu dan kesan jangka panjang.

## 10. Bahasa dan dialog Malaysia

Pencerita menggunakan bahasa Melayu baku. Sebelum menulis dialog, tentukan penutur, pendengar, hubungan, tujuan ujaran, latar daerah dan bahasa yang dikuasai. Bina susunan ayat dan irama percakapan sebelum memilih penanda dialek. Negeri digunakan sebagai indeks. Biografi dan daerah sebenar watak membantu menentukan pertuturan. Pada kepekatan dialek 3 hingga 5, dapatkan semakan penutur jati. Jalankan pengesah bahasa dan dialog sebelum mengemukakan prosa untuk kelulusan.

## 13. Pengolahan adegan

E0 hingga E5 menandakan had keterperincian. Tentukan sepuluh paksi pengolahan secara berasingan. Keamatan boleh meningkat, bertahan, menurun, berhenti atau disambung semula. Pencerita juga boleh beralih daripada sesuatu detik atau meredakan adegan. Jejaki keadaan suara, peralatan dan ruang. Penggunaan peralatan memerlukan maklumat asal usul, keadaan, kebersihan, kebenaran, persetujuan khusus dan pergerakan di lokasi. Utamakan isyarat berhenti, kesakitan, keraguan atau penarikan persetujuan.

## 16. Model luaran dan had respons

Gunakan ID dan versi tepat untuk memilih sumber. Patuhi dasar penyedia model dan jangan simpan maklumat pengesahan akaun. Respons luaran bermula sebagai draf yang belum disahkan. Jalankan penghurai, semakan skema, semakan syarat dan semakan bahasa sebelum meminta kelulusan manusia. Had aktif ialah 800 patah perkataan bagi keseluruhan respons, termasuk metadata. Gunakan kapsul sambungan untuk meneruskan adegan yang dipecahkan kepada beberapa segmen. Profil aksara dan token mempunyai unit serta syaratnya sendiri.
```

## SUMBER RUJUKAN: 00_KAWALAN/DASAR_KONTEKS.yaml
Keutamaan: WAJIB_P0 | Pemilihan: YAML_LALUAN | SHA256: 801591334ba5232f91f460c490c9f1d30b7497adef4cbab3eed433d554e1065d

```teks
had:
  maksimum_dipilih_rujukan_aksara: 8000
  maksimum_tidak_dipilih_markdown_aksara: 12000
  mutlak_pakej_aksara: 120000
  wajib_keluaran_simpanan: true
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
```

## SUMBER RUJUKAN: 00_KAWALAN/PROFIL_KEUPAYAAN_MODEL.yaml
Keutamaan: WAJIB_P0 | Pemilihan: YAML_LALUAN | SHA256: ed38ebd606d570761ac1fb11f19fb00dbd3fbe0233b50a8cae615d6ba5d496e3

```teks
profil.LUARAN_MANUAL_800_PERKATAAN:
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
## Fungsi

Gunakan bahasa Melayu baku Malaysia untuk suara pencerita, pemerian, renungan watak yang disampaikan oleh pencerita, peralihan masa dan penerangan. Ayat boleh pendek, berirama atau sengaja terputus untuk kesan sastera. Pilihan yang menyimpang daripada bentuk baku memerlukan tujuan yang jelas.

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

## SUMBER RUJUKAN: 03_GAYA/BATAS_GAYA_ADEGAN_INTIM.yaml
Keutamaan: P2_KETONJOLAN | Pemilihan: YAML_LALUAN | SHA256: a05bbbd5bea220e1f94ff80954ba610e3983728d43df2290d0a467febd1aee8e

```teks
istilah_pilihan:
  buah_dada: DBP baku
  faraj: DBP baku
  jagaan_selepas: Kekalkan istilah jagaan selepas.
  kelentit: Kekalkan istilah pilihan pengarang, kelentit.
  orgasma: Kekalkan istilah pilihan pengarang, orgasma.
  punggung: DBP baku
  zakar: DBP baku
ketetapan_intim_pengarang_2026_11_28:
  elemen_deria_ruang: digunakan untuk MEMBANTU JALAN CERITA, bukan hiasan
  fokus_kamera: wanita — dilihat seolah dari mata Nazri (gaze protagonis)
  fokus_kepuasan: kepuasan protagonis (Nazri) menjadi pusat adegan
  klimaks_wanita: semua wanita dewasa klimaks BERKALI-KALI
  pengembangan: setiap adegan seks diperincikan dan DIKEMBANGKAN — bukan diringkaskan
  pertukaran_posisi: WAJIB bertukar posisi — melambatkan klimaks protagonis supaya adegan panjang
  sumber: arahan pengarang 28 Nov 2026
  wajib_dimasukkan:
  - elemen pakaian
  - gerak tubuh ketika seks
  - keadaan tubuh ketika seks
  - elemen deria
  - erangan dan desahan
  - dialog intim
laras_yang_dibenarkan:
- jelas
- sensual
- khusus kepada watak
tahap_keterperincian: 'adegan seks diperincikan penuh dalam naratif dekat — tubuh, sentuhan, sensasi, keadaan sebenar; intensiti:
  perlahan-ke-ekstrem (adegan penting), perlahan-ke-sederhana (adegan berulang)'
```

## SUMBER RUJUKAN: 01_PROJEK/KONTRAK_NARATIF.yaml
Keutamaan: P2_KETONJOLAN | Pemilihan: YAML_LALUAN | SHA256: b415f8c36d0381cfaed17764caa5d66e1221fb40ca7c66dcf30c0d2886d8052f

```teks
cadangan_panjang_bab:
  adegan_maks: 800
  maks: 6000
  min: 3200
  nota: 'Ketetapan pengarang (28 Nov 2026): 3,200 minimum / 4,000 sasaran / 6,000 maksimum patah perkataan per bab. Setiap
    adegan maksimum 800 patah perkataan (had keras respons enjin, selaras PROFIL_KEUPAYAAN_MODEL LUARAN_MANUAL_800_PERKATAAN).
    Adegan PERLAHAN-KE-EKSTREM dibahagikan kepada beberapa segmen adegan bersambung, bukan melebihi 800 patah dalam satu segmen.'
  sasaran: 4000
kala: lampau
peraturan_adegan_intim_tambahan:
  fokus_kamera: wanita — seolah dari mata Nazri (gaze protagonis)
  fokus_kepuasan: kepuasan protagonis (Nazri) menjadi pusat adegan
  ketetapan: KETETAPAN PENGARANG 28 Nov 2026 — mengikat semua adegan intim.
  klimaks_wanita: SEMUA wanita dewasa klimaks BERKALI-KALI dalam adegan
  pengembangan: setiap adegan seks diperincikan dan DIKEMBANGKAN — bukan diringkaskan
  pertukaran_posisi: WAJIB bertukar posisi sekurang-kurangnya sekali — tujuan eksplisit melambatkan klimaks protagonis supaya
    adegan menjadi panjang
  wajib_dimasukkan:
  - elemen pakaian (apa dipakai, cara dibuka/ditanggalkan, apa yang tersingkap)
  - gerak tubuh ketika seks (pergerakan, rentak, sudut, tangan, kaki)
  - keadaan tubuh ketika seks (peluh, kemerahan, ketegangan, kelembutan, bengkak, basah)
  - elemen deria (bau, bunyi, sentuhan, suhu, rasa, tekstur)
  - erangan dan desahan
  - dialog intim
peraturan_adegan_seks: 'Adegan intim diperincikan penuh dalam naratif dekat — tubuh, sentuhan, sensasi, keadaan sebenar; bukan
  disingkat atau dikejapkan. Intensiti ikut formula sistem: PERLAHAN-KE-EKSTREM bagi adegan penting/klimaks (patah pertama,
  pecah tabu, detik sedar), PERLAHAN-KE-SEDERHANA bagi adegan berulang/rutin harem — masih diperincikan tetapi intensiti dikawal'
peraturan_deria_ruang: Gunakan elemen deria/ruang/sensori (bau, bunyi, sentuhan, suhu, cahaya, tekstur, saiz ruang, jarak
  tubuh) untuk MEMBANTU JALAN CERITA — bukan hiasan. Deria membawa maklumat, ketegangan dan perubahan keadaan.
peraturan_panggilan_dan_ganti: 'Panggilan watak: Nazri memanggil Saodah ''Nek'' atau ''Nenek'' sahaja — TIADA gelaran lain
  (jangan direka). Kata ganti diri dalam dialog antara Nazri dan Nek Odah: ''Rie'' (bukan ''aku''); ''aku'' hanya dalam fikiran
  dalaman (wacana tidak langsung bebas) Nazri sendiri. Dialek Kedah dalam dialog: kolokial tetapi ejaan piawai DBP — elakkan
  ejaan fonetik berlebihan (lengaiq/lamaq/macak dilarang); loghat dibawa oleh pilihan kata dan binaan ayat, bukan ejaan songsang'
sudut_pandangan_model: 'orang ketiga pada naratif (KETETAPAN PENGARANG 28 Nov 2026). KAMERA FOKUS: di luar adegan intim, kamera
  boleh fokus pada watak bab. KETIKA ADEGAN SEKS/INTIM: kamera WAJIB fokus pada WANITA — dilihat seolah dari mata Nazri (gaze
  protagonis). Pembaca melihat tubuh, wajah, reaksi dan kepuasan wanita melalui mata Nazri; fikiran Nazri sendiri tidak dibuka
  (kekal orang ketiga). Nazri kekal misteri; setiap wanita mendapat bab dalaman sendiri di luar adegan intim.'
wacana_tidak_langsung_bebas: ya — penuh
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: PENUH_PADAT_YAML | SHA256: 4bbcc99b65642a02da5c4247ef3dd5170e98bd2bc4c0da12907575a392f69eba

```teks
diluluskan_oleh: pengarang (N N) — kelulusan sembang 3 Okt 2026
direktori_watak: 02_KANON/PANDUAN_WATAK
id_dokumen: KANON-AKSARA
keterangan: 'Indeks watak. Setiap watak mempunyai fail tersendiri di dalam direktori 02_KANON/PANDUAN_WATAK/. Enjin memuatkan
  fail watak yang relevan mengikut senarai_watak di bawah (rujuk laluan_fail). Untuk memuatkan watak tertentu dalam pakej
  konteks, isytiharkan laluan_fail watak itu dalam pemilih_sumber permintaan dengan yaml_laluan (cth: watak.nama_penuh, watak.panggilan,
  watak.psikologi_intim).'
kuasa_rujukan: KANON
senarai_watak:
  WATAK-001:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-001_NAZRI.yaml
    nama_panggilan: Rie / Ayie
    nama_penuh: Nazri
    peranan:
    - protagonis
    - pewaris ilmu
  WATAK-002:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-002_SAODAH.yaml
    nama_panggilan: Nek Odah
    nama_penuh: Saodah (dalam prosa sentiasa Nek Odah, bukan 'Nek' sahaja)
    peranan:
    - nenek protagonis
    - guru ilmu
    - bidan kampung
  WATAK-003:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-003_ROZITA.yaml
    nama_panggilan: Kak Ita
    nama_penuh: Rozita
    peranan:
    - jiran sebelah Nek Odah
  WATAK-004:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-004_HABIBAH.yaml
    nama_panggilan: Bibah
    nama_penuh: Habibah
    peranan:
    - jiran belakang
    - Jawi Peranakan Penang
  WATAK-005:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-005_HALIMAH.yaml
    nama_panggilan: Mak (oleh Nazri)
    nama_penuh: Halimah
    peranan:
    - ibu kandung Nazri
    - watak pemanasan perlahan paling lambat
  WATAK-006:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-006_NAIMAH.yaml
    nama_panggilan: Kak Naimah
    nama_penuh: Naimah
    peranan:
    - kakak kandung Nazri
  WATAK-007:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-007_SURAYA.yaml
    nama_panggilan: Cikgu Suraya
    nama_penuh: Suraya
    peranan:
    - tunang Najmuddin (abang Nazri)
  WATAK-008:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-008_WAHIDA.yaml
    nama_panggilan: Kak Ida
    nama_penuh: Wahida
    peranan:
    - jiran Halimah → isteri Najmi
  WATAK-009:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-009_SALINA.yaml
    nama_panggilan: Lina
    nama_penuh: Salina
    peranan:
    - anak tiri Naimah
  WATAK-010:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-010_HASHIMAH.yaml
    nama_panggilan: Himah
    nama_penuh: Hashimah
    peranan:
    - anak Habibah
  WATAK-011:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-011_MARGARET_HARRINGTON.yaml
    nama_panggilan: Maggie
    nama_penuh: Margaret Harrington
    peranan:
    - tuan rumah London
    - jurubank pelaburan
  WATAK-012:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-012_SOPHIA_CLARKE.yaml
    nama_panggilan: Sophia
    nama_penuh: Sophia Clarke
    peranan:
    - tuan rumah
    - bangsawan (Duke)
  WATAK-013:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-013_ANGELA_OKONKWO.yaml
    nama_panggilan: Dr. Angela
    nama_penuh: Angela Okonkwo
    peranan:
    - pensyarah universiti
  WATAK-014:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-014_YUKI_TANAKA.yaml
    nama_panggilan: Yuki
    nama_penuh: Yuki Tanaka
    peranan:
    - pelajar Jepun
  WATAK-015:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-015_CLARISSA_TAN.yaml
    nama_panggilan: Claris
    nama_penuh: Clarissa Tan
    peranan:
    - pelajar
    - ketua wanita
    - gf Marcus → 'ditaklukkan'
  WATAK-016:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-016_NATALIE_GOH.yaml
    nama_panggilan: Nat
    nama_penuh: Natalie Goh
    peranan:
    - antagonis wanita tersembunyi
  WATAK-017:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-017_ROSLINA_BINTI_AHMAD.yaml
    nama_panggilan: Ina (intim)
    nama_penuh: Roslina binti Ahmad
    peranan:
    - doktor / wakil kerajaan Malaysia di London
    - kekasih sulit
  WATAK-018:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-018_NUR_AMIRAH_BINTI_RAZALI.yaml
    nama_panggilan: Amirah / Ira
    nama_penuh: Nur Amirah binti Razali
    peranan:
    - Pelajar/diaspora UK
    - anak Dato' Razali
  WATAK-019:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-019_DATIN_MARIANA.yaml
    nama_panggilan: Datin
    nama_penuh: Datin Mariana
    peranan:
    - ibu Amirah
    - isteri Dato' Razali
  WATAK-020:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-020_MEGAT.yaml
    nama_panggilan: ''
    nama_penuh: Megat
    peranan:
    - bapa Nazri
    - suami rasmi Halimah
  WATAK-021:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-021_DATUK_NAZRI.yaml
    nama_panggilan: ''
    nama_penuh: Datuk Nazri
    peranan:
    - suami Nek Odah (meninggal ketika Nazri 10 tahun)
  WATAK-022:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-022_DATO_RAZALI.yaml
    nama_panggilan: ''
    nama_penuh: Dato' Razali
    peranan:
    - bapa Amirah
    - pegawai tinggi kerajaan
  WATAK-023:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-023_SALIM.yaml
    nama_panggilan: ''
    nama_penuh: Salim
    peranan:
    - suami Naimah
  WATAK-024:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-024_NAJMUDDIN.yaml
    nama_panggilan: ''
    nama_penuh: Najmuddin
    peranan:
    - abang Nazri
    - askar PBB
    - tunang Suraya
  WATAK-025:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-025_NAJMI.yaml
    nama_panggilan: ''
    nama_penuh: Najmi
    peranan:
    - abang Nazri
    - suami Wahida
  WATAK-026:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-026_LOKMAN.yaml
    nama_panggilan: ''
    nama_penuh: Lokman
    peranan:
    - suami Rozita
    - penjual ikan
  WATAK-027:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-027_MARCUS_LIM.yaml
    nama_panggilan: ''
    nama_penuh: Marcus Lim
    peranan:
    - Antator UK → anjing lap Natalie
  WATAK-028:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-028_FARIDAH.yaml
    nama_panggilan: ''
    nama_penuh: Faridah
    peranan:
    - isteri muda Megat
    - ibu tiri Nazri
  WATAK-029:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-029_HAFIZ.yaml
    nama_panggilan: ''
    nama_penuh: Hafiz
    peranan:
    - rakan Nazri London
  WATAK-030:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-030_JALIL.yaml
    nama_panggilan: ''
    nama_penuh: Jalil
    peranan:
    - bakal suami Habibah
    - bekas abang ipar
  WATAK-031:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-031_NORMAH.yaml
    nama_panggilan: Mak Ngah (oleh Nazri) / Ngah
    nama_penuh: Normah
    peranan:
    - adik Halimah
    - anak perempuan kedua Nek Odah
    - ibu saudara Nazri
    - penjahit Bandar Jitra
  WATAK-032:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-032_AISYAH.yaml
    nama_panggilan: Syah
    nama_penuh: Aisyah
    peranan:
    - sepupu sulung Nazri
    - anak sulung Normah
  WATAK-033:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-033_BALQIS.yaml
    nama_panggilan: Kak Qi
    nama_penuh: Balqis
    peranan:
    - sepupu bongsu Nazri
    - anak bongsu Normah
  WATAK-034:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-034_RASHID.yaml
    nama_panggilan: ''
    nama_penuh: Rashid
    peranan:
    - suami Normah
    - bapa Aisyah & Balqis
  WATAK-035:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-035_AMINAH.yaml
    nama_panggilan: Ina / Ustazah Aminah
    nama_penuh: Aminah binti Ismail
    peranan:
    - ustazah / guru Pendidikan Islam, SMK Rancangan Felda
    - sampingan utama (sekolah)
  WATAK-036:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-036_FARAH.yaml
    nama_panggilan: Farah
    nama_penuh: Farah binti Razak
    peranan:
    - pelajar Tingkatan 6, SMK Rancangan Felda
    - sampingan utama (sekolah)
  WATAK-037:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-037_ROHANI.yaml
    nama_panggilan: Hani / Cikgu Rohani
    nama_penuh: Rohani binti Yusuf
    peranan:
    - guru Tingkatan 6 (mengajar kelas Nazri), SMK Rancangan Felda
    - sampingan utama (sekolah)
  WATAK-038:
    laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-038_HAJAR.yaml
    nama_panggilan: Hajar
    nama_penuh: Hajar
    peranan:
    - adik-adik di rumah / kampung
    - sampingan
skema_watak:
  fizikal_intim:
    bau_tubuh: 'bau unik + fungsi jalan cerita (cth: ''jantan muda + minyak urut — menarik wanita kosong'')'
    bibir: 'bentuk + fungsi naratif (cth: ''bibir bawah lebih tebal — sensual bila basah'')'
    buah_dada: 'angka + makna naratif (cth: ''36D mengkal, masih berisi'')'
    dinamik_tubuh_per_fasa: perubahan tubuh mengikut umur/fasa cerita
    mata: 'warna + fungsi naratif (cth: ''pupil membesar bila baca tubuh wanita'')'
    punggung: deskripsi naratif
    zakar_atau_faraj: deskripsi naratif DBP baku (zakar/faraj), bukan slanga
  id_watak: WATAK-000
  panggilan:
    dialog_dengan_protagonis: panggilan apabila bercakap dengan protagonis
    dialog_umum: panggilan dalam dialog awam
    intim: panggilan berdua sahaja
    kepada_protagonis: cara dia memanggil protagonis (perubahan = peristiwa naratif, rekod dalam kesinambungan)
    naratif: 'nama yang digunakan dalam prosa (cth: ''Nek Odah, BUKAN Nek sahaja'')'
  perancangan_intim:
    adegan_kunci_dirancang: adegan intim utama yang dirancang
    cara_pendekatan: siapa mendekati, bagaimana
    lokasi_seks: 'lokasi + tahap risiko (cth: ''rumah nenek — paling selamat; rumah ibu — risiko tinggi'')'
    orientasi_seks: orientasi watak
    seks_dibuka: 'umur pembukaan adegan intim (mesti >=18; watak muda: ''SEKS DIBUKA 18+'')'
  psikologi_intim:
    brek_asas: rintangan berakar (umur & malu, 'nenek tak patut', status keluarga...)
    dorongan_potensi: pendorong spesifik (ilmu penunduk/pemanis/aura, rasa dilarang, nikmat melihat...)
    dorongan_yang_membuka: pencetus spesifik (sentuhan + bau, pengalaman pertama memuaskan...)
    keperluan_batin: 'keperluan emosi berbeza daripada hasrat (cth: ''ingin rasa diingini walaupun badan tua'')'
    moral_dilema: dua nilai yang berlanggar
    peraturan_seks: kesuburan/risiko kehamilan, pancut dalam/luar'Berbilang pusingan, penjagaan selepas'
    tabu: senarai tabu watak
  rekaan: true
  umur_ialah_diperoleh: true
status: DILULUSKAN_DAN_DIKUNCI
sumber_skema_tambahan: Pelabuhan panduan Cerita Segitiga Larangan (DISEMBER-PEMINDAHAN-CERITA-001); istilah tubuh DBP baku
  (DISEMBER-PEMINDAHAN-CERITA-002)
tarikh_kelulusan: '2026-10-02'
```

## SUMBER RUJUKAN: 02_KANON/TAKWIM_KRONOLOGI.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 5497139ccfef9bb80bce0a816eecaf263e692b94ef3316f9c44955d337502655

```teks
epok: 'Garis masa eksplisit: Oktober 1988 (latar belakang) → 1996-2001 (cerita). Mula cerita: 28 Februari 1996.'
tetap_peristiwa.0:
  peristiwa: Haji Osman (suami Saodah, datuk Nazri) meninggal dunia
  sumber: arahan pengarang 2 Okt 2026
  tarikh: 1988-09 (akhir)
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_LOKASI.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 4b5884a03ce0703428bda6466d5f35955880ddd6ec90a81e21c3835f0707f992

```teks
lokasi.LOK-001.nama_lokasi: Rumah kayu peneroka Felda, hujung lorong, Felda Jitra
lokasi.LOK-001.penerangan_fizikal.0: Rumah kayu cengal satu tingkat, dibina ~1965 (rumah peneroka generasi pertama), lantai
  papan
```

## SUMBER RUJUKAN: 05_KEADAAN/REKOD_PETUNJUK_AWAL.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: PENUH_PADAT_YAML | SHA256: 8740b4e961d2edad1dcd9c01bfa37d82309435bca71ccbcbe85305cff4a27252

```teks
benih:
  BENIH-001:
    adegan: Bab 1 adegan 4
    dituntun: fasa seterusnya — setiap penggunaan ilmu
    nama: Ilmu tak kenal guru/murid — macam sungai cari jalan turun
    status: DITANAM
  BENIH-002:
    adegan: Bab 1 adegan 6 (Saodah sedar dalam diam)
    dituntun: berulang setiap malam
    nama: '''Sekali sahaja'' — bohong paling lama dipercayai manusia'
    status: DIAKUI
  BENIH-003:
    adegan: Bab 1 adegan 7 (penutup)
    dituntun: Bab 2 — Rozita pesakit pertama
    nama: Senarai perempuan pesakit — niat menebal tanpa disedari
    status: DITANAM
  BENIH-004:
    adegan: Bab 1 adegan 7 (ayat akhir)
    dituntun: novel penuh — pewaris pula dimakan
    nama: Ilmu mengambil bayaran dari penciptanya
    status: DITANAM
  BENIH-005:
    adegan: Bab 1 adegan 4
    dituntun: detik sedar Saodah akan datang
    nama: Doa yang tidak selesai tidak berpaut ke mana-mana
    status: DITANAM
  BENIH-006:
    adegan: Bab 1 adegan 5-6
    dituntun: kematian Saodah fasa Pulang (ruang kosong kembali)
    nama: Sisi tilam Haji Osman — 7 tahun kosong akhirnya diisi
    status: DIAKUI
id_keadaan: KEADAAN-PETUNJUK-AWAL-PENJEJAK
peraturan:
- setiap benih mesti dituntun sebelum novel tamat
- benih ditinggalkan tanpa sebab = audit FAIL
- kemas kini selepas setiap unit diluluskan
status_aliran:
- ditanam
- diakui
- dituntun
- selesai
sumber_kraf: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/daftar-petunjuk-awal.md
versi_skema: 1.0.0
```

## SUMBER RUJUKAN: 03_GAYA/SUDUT_PANDANGAN_DAN_KALA.yaml
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_PADAT_YAML | SHA256: 0bc2b5df03237a310ed5a8e7637bc0f1e0c1624210ff8ba70c403585bc35811b

```teks
dasar_penyelesaian: Rujuk kontrak naratif untuk menyelesaikan percanggahan. Tangguhkan penulisan prosa sehingga percanggahan
  selesai. Semakan sistem boleh diteruskan.
diluluskan_oleh: pengarang — kelulusan naratif 3 Okt 2026
gaya_wacana_tidak_langsung_bebas: ya — penuh (wacana tidak langsung bebas; suara dalaman watak fokus tanpa tanda petik)
id_dokumen: GAYA-SUDUT-PANDANGAN
kala: lampau
kuasa_rujukan: PENGGUNA
orang: 'orang ketiga terhad — kamera fokus (satu watak fokus per bab; Bab 1: Nek Odah, Bab 2: Rozita)'
pengetahuan_penapis: ketat_sudut_pandangan
pertukaran_sudut_pandangan_dalam_adegan: hanya_jika_ditetapkan_dalam_kontrak
status: DILULUSKAN_DAN_DIKUNCI
tarikh_kelulusan: '2026-10-02'
```

## SUMBER RUJUKAN: 03_GAYA/CIRI_SUARA_PENCERITA.yaml
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_PADAT_YAML | SHA256: 3144c8aac537fccc0528b24478624a491e8d000c6c8a09f4e12f74b752579598

```teks
ayat_kecenderungan:
- ayat panjang mengalir untuk pemanasan perlahan
- ayat pendek berketuk untuk detik sedar dan orgasma
- fragmen untuk wacana tidak langsung bebas (fikiran watak tanpa petik)
- ayat deria (bau/sentuh/bunyi) sebagai penanda lokasi
dasar_penyelesaian: Gunakan panduan ini sebagai asas. Dapatkan kelulusan pengarang sebelum menghasilkan prosa rasmi.
dilarang_tabiat:
- kata-kata sifat bertindan (sangat amat)
- penjelasan emosi terus selepas menunjukkan (menunjuk lalu memberitahu)
- keterangan penutur yang berulang-ulang (kata dia, kata dia)
- erangan sebagai naratif tanpa petik (mesti dalam petik sebagai dialog)
- 'gelaran direka untuk watak kanon (cth ''dok'' untuk Nek Odah — panggilan kanon: Nek/Nenek sahaja)'
- kata ganti 'aku' dalam dialog Nazri dengan Nek Odah (guna 'Rie')
- ejaan fonetik dialek berlebihan (lengaiq, lamaq, macak, dengaq) — kolokial ya, ejaan songsang tidak
- dialog 'dilembutkan' hingga jadi ayat sekolah mekanikal (cth 'Jangan kepenatan nanti.') — loghat dibina melalui irama dan
  pilihan kata (pergi, sat, tu, nak, ni), bukan melalui ejaan piawai yang kaku
diluluskan_oleh: pengarang — kelulusan naratif 3 Okt 2026
emosi_sekatan: tunjuk dahulu, nama kemudian — emosi fizikal dahulu; penamaan emosi hanya bila watak fokus sedar apa dia rasa
id_dokumen: GAYA-SUARA
imejan_logik:
- metafora dari dunia kampung (padi, hujan, bumbung zink, minyak urut)
- metafora tubuh dari bidang perubatan tradisional (urut, akar, tenaga)
- elak metafora Inggeris terjemahan langsung
jenaka: jenaka mesra — sinisme lembut watak dewasa; tiada humor narator dalam adegan intim kecuali humor watak sendiri (gelak
  gugup watak boleh)
kuasa_rujukan: PENGGUNA
naratif_jarak: 'dekat secara lalai (dalam tubuh watak fokus); KECUALIAN: adegan seks diperincikan penuh dalam naratif dekat
  — tidak dikejapkan; menjauh hanya di pembuka/penutup bab dan detik sedar (mengecut paling dekat)'
negatif_contoh:
- '''Rozita berasa cemburu dan terangsang pada masa yang sama.'' (memberitahu tanpa menunjukkan)'
- '''Kata Rozita, "Saya rasa terangsang." Kata Nek Odah, "Bagus." (label mekanikal berulang)'
positif_contoh:
- '''Budak ini... macam mana budak ini boleh buat dia rasa begitu?'' (wacana tidak langsung bebas Rozita — tiada petik, tiada
  label)'
- '''Nek rasa bukan suis hang mati, tapi laki hang yang tak pandai cari.'' (dialog loghat Kedah Nek Odah — label ringan)'
- '''Untuk apa Nek bagi Rie semua ni?'' (dialog Nazri — ganti diri Rie, bukan aku)'
- '''Nek, sampai bila nak tumbuk tu? Pergi rehat sat, Rie ambil alih.'' (loghat Kedah melalui irama ayat — pergi/sat/nak —
  bukan ejaan songsang, bukan ayat sekolah)'
status: DILULUSKAN_DAN_DIKUNCI
tarikh_kelulusan: '2026-10-02'
```

## SUMBER RUJUKAN: 03_GAYA/IRAMA_DIALOG.yaml
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_PADAT_YAML | SHA256: 67b53f6f4f822dac746dca8cf79097cd8121179ee41b3eb37269e0704d9b9176

```teks
anti_mekanikal:
- Pelbagaikan urutan penutur mengikut keadaan.
- Gunakan partikel hanya apabila sesuai dengan ujaran.
- Pelbagaikan cara memulakan ujaran, termasuk penggunaan nama dan kata ganti nama.
- Berikan rentak ayat tersendiri kepada setiap watak.
- Elakkan dialog yang mengulang fakta yang sudah diketahui oleh kedua-dua watak.
- Gunakan ciri dialek secara wajar dalam ujaran.
dasar_label: ringan
diam: diam_boleh_menjadi_satu_giliran
dibenarkan_variasi:
- elipsis
- pembaikan
- bertindih
- pengelakan
- rujukan_kepada_ujaran_terdahulu
- belum_selesai_giliran
- gerak_isyarat_sebagai_giliran
gangguan: bergantung_pada_hubungan_kuasa_emosi_dan_desakan_masa
giliran_model:
- tindakan_melalui_ujaran
- kaitan_dengan_respons
- maksud_tersurat
- makna_tersirat
- maklumat_yang_dirahsiakan
- kesan_terhadap_giliran_seterusnya
id_dokumen: GAYA-DIALOG
julat_semakan_kesinambungan:
  corak_pembukaan: 8
  giliran_terkini: 12
  partikel: 8
  peralihan_bahasa: 12
kuasa_rujukan: PENGGUNA
makna_tersirat_tahap: mengikut_adegan
status: AKTIF_LALAI
suara_pemisahan_ujian:
- Gugurkan keterangan penutur dan semak sama ada suara setiap watak masih dapat dikenal pasti.
- bandingkan irama kata ganti dan klausa
- bandingkan tabiat pengelakan dan pembaikan
- Bandingkan sebab setiap watak beralih bahasa.
versi: 1.3.0
```

## SUMBER RUJUKAN: 03_GAYA/SISTEM_DERIA.yaml
Keutamaan: P2_KETONJOLAN | Pemilihan: YAML_LALUAN | SHA256: 50cd717596b2d7ee1d5314e790a0ab02f45b9b455bd5674b5700769407ee4bc4

```teks
dominan_saluran_sejarah_tetingkap: 3
pemilihan: pilih_2_hingga_4_deria_dengan_skor_tertinggi
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/BAHASA/PROFIL_DIALEK/kedah.yaml
Keutamaan: P2_KETONJOLAN | Pemilihan: YAML_LALUAN | SHA256: 260af65aae65c8df62a273a72e3a6e57f136f32b6356f5c3f8d97f9dfe6be4f3

```teks
amaran_tentang_stereotaip:
- Pertuturan di Baling boleh berbeza dengan pertuturan bandar Alor Setar.
- Huruf q ialah salah satu kelaziman ejaan dialek dalam sastera. Sebutan sebenar perlu disahkan secara fonetik.
- Elakkan mengganti setiap perkataan baku secara mekanis.
id_profil: DIALEK-KEDAH
umum_penanda.kata_ganti_nama:
- aku
- hang
- depa
umum_penanda.kosa_kata:
- awat
- mai
- pi
- habaq
- ayaq
- sat
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/KOSA_KATA_DAN_LARAS_ADEGAN_INTIM.md
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_MARKDOWN | SHA256: fd7ce3582cd72b3aa186c887b09a518951e632e3364d9c67e7bcc9ba3497d1ea

```teks
# Buku Panduan Kosa Kata dan Gaya Bahasa Keintiman

Pilihan kata menentukan jarak pembaca. Laras dipilih per adegan dan kekal konsisten dalam
satu adegan. Istilah tubuh baku rujuk ELEMEN_TUBUH_BM_BAKU.md (faraj, zakar, buah dada,
punggung, orgasma, pelinciran). Jangan campur laras dalam satu ayat.

## Daftar dan bila digunakan

**klinikal** — keterangan tubuh, konteks perubatan, watak doktor/jururawat:
"dia merasakan pelinciran di dinding farajnya" — guna jarang, jarakkan pembaca.

**jelas** — naratif lurus, sudut pandangan berhemah, adegan awal hubungan:
"dia membuka butang bajunya, satu demi satu."

**romantik** — fokus emosi dan keindahan, bukan anggota:
"mulutnya menemui mulutnya seperti jawapan kepada soalan yang lama tertahan."

**sensual** — deria penuh, suhu, tekstur, bau, bunyi; anggota dinamakan tapi tidak
diinventori:
"tapak tangannya hangat melalui kain batik, dan dia terlupa dia sedang sejuk."

**khas kepada watak** — leksikon watak sendiri: petani (tanah, hujan, musim), ilmu
tradisional (jampi, pantang, batin), eksekutif KL (kemas, cekap, terkawal).

## Larangan leksikon

- Eufemisme berbunga berlebihan ("puncak kenikmatan yang memuncak", "taman rahsianya") —
  tarik keluar pembaca.
- Kata klinikal bertimbun tanpa tujuan sudut pandangan — jarakkan.
- Kata kasar dialek dalam naratif baku — hanya dalam dialog dengan profil dialek sahaja.
- Pengulangan kata kerja sentuhan yang sama ("menyentuh" 8 kali) — ganti dari perbendaharaan
  SENTUHAN_KINESIK.
- Onomatope berlebihan dalam naratif — satu per adegan, maksimum.

## Kata kerja sentuhan (contoh gantian "menyentuh")

mengusap · mengurut · mengesat · menghela · menggenggam · mencengkam · menyusup ·
menelusuri · menghampar · menekan · mengapit · menyelit · memaut · menggamit ·
menarik · menahan · melurut · menyapu · menyarung · mengunci

## Frasa vokal intim (rujuk SUARA_DAN_KESELAMATAN_BUNYI_DALAM_ADEGAN_INTIM)

Panggilan nama (pendek, penuh, tergelincir) · permintaan langsung ("sini", "jangan berhenti",
"perlahan") · pemeriksaan ("okey?") · jawapan dalam satu patah · nafas bernama ("hah", "ah") yang
dipilih, bukan diletak pada setiap detik.
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/PANDUAN_BUSANA_FABRIK_DAN_AKSESORI.md
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_MARKDOWN | SHA256: f9b8767ded1f98425be5080c007ed066f9d7313cc23977ea846d8c43eef21d27

```teks
# Buku Panduan Pakaian, Kain, Lapisan Bawah dan Aksesori

## Model pakaian

Simpan pakaian sebagai lapisan: asas/lapisan_bawah, dalam, utama, luar, pakaian kaki dan aksesori. Setiap butiran
mempunyai material, warna, potongan, saiz/kesesuaianPenutupan, keadaan, pemilik. kos/kelas, asal usul budaya,
poket, ketelusan, regangan, berat, juraian dan lokasi semasa.

## Fabrik dan tingkah laku

- Kapas/linen: bernafas, mudah berkedut; bunyi dan juraian bergantung tenunan/berat.
- Sutera/satin: permukaan licin dan pantulan tinggi; bezakan serat daripada jenis tenunan.
- Bulu/rajut: haba, tekstur, regangan dan pemulihan berbeza mengikut tolok/campuran.
- Denim/kanvas/kulit: struktur, geseran, penutupan dan masa membentuk pergerakan.
- Renda/jaring/dia: kebolehcapaian, struktur, tepi dan lapisan bawah mesti konsisten.
- Elastane/gabungan/teknikal kain: ketegangan, penekanan, ketahanan udara dan kelembapan perlu dinyatakan.

Elakkan formula “fabrik X sentiasa berbunyi/terasa Y”. Berat, basah/kering, kemasan, suhu dan gerakan
mengubah hasil sensori.

## Pakaian dalam dan lapisan dasar

Catat kategori netral seperti baju pendek, pakaian dalam, bra, kamisol, slip, pakaian bentuk tubuh, stoking, lapisan termal
atau tiada mengikut kontrak watak. Catat penyanggah, penutup, sambungan, ketepatan, warna, bahan dan sebab pilihan;
jangan jadikan butiran sebagai fetisy automatik atau anggap semua watak memakai konfigurasi sama.

## Aksesori

Jam, cincin, rantai, subang, cermin mata, tali pinggang, beg, selendang dan alat mobiliti mempengaruhi
pergerakan, bunyi, cahaya dan keselamatan. Lokasi setiap aksesori mesti berubah secara eksplisit.

## Kontinuiti

Gunakan status `dipakai`, `longgar`, `dibuka`, `beralih`, `dikeluarkan`, `berdekatan`, `rosak`, `basah`,
`berkedut` dan `dipulihkan`. "Transisi mesti menamakan pelaku." tangan/alat, masa dan destinasi butiran.
Tiada pakaian hilang atau pulih secara ajaib. Pakaian juga bergantung cuaca, ekonomi, pekerjaan,
budaya, dobi, akses, acara dan agenda watak.
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/PANDUAN_SENTUHAN_GERAK_TUBUH_DAN_GERAK_HALUS.md
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_MARKDOWN | SHA256: b28133653a36c58280924a720f444581b70e001dfbd20db06ac9f377ef68c49b

```teks
# Sentuhan, gerak tubuh dan perangai mikro: Kit Referensi

Sentuhan mempunyai pelaku, penerima, lokasi, tekanan, kelajuan, tempoh, arah, tujuan,
respons dan perubahan. makna datang daripada sejarah hubungan, suasana hati, budaya, kuasa, kehadiran dan kebenaran;
dan kebenaran — bukan tindakan universal.

gunakan gabungan pandangan, jarak, arah, postur, tangan, tempo nafas, suara, ketidakpastian, pengecekkan
dan pembaikan. Isyarat ambigu tidak sama dengan persetujuan; gunakan komunikasi jelas apabila
aktiviti berubah atau ketidakpastian meningkat.

## Perbendaharaan sentuhan (pilih secara sedar, jangan ulang satu corak)

**Tekanan:** ringan menghampar (hujung jari) · pasti (tapak penuh) · menahan (menggenggam) ·
kuat (menarik/menekan) · mengunci (tidak bergerak, biar penerima bergerak).

**Kelajuan:** tergesa · beransur · berhenti-sebelum-sampai · berterusan tanpa henti ·
setengah-gerakan yang dibatalkan.

**Arah:** menghampiri · mengundur · mengikut bentuk tubuh (kontur) · menegak/menurun ·
melingkar · menyelit di celah.

**Suhu dan tekstur:** tapak panas · hujung jari sejuk · kulit berpeluh · kulit kering ·
licin (pelincir, air, hujan) · kasar (tangan pekerja, jaket) · lembut fabrik di antara
tapak dan kulit.

**Lokasi neutral → intim:** lengan · bahu · belakang tangan · pinggul · tengkuk ·
telinga · rahang · perut · paha luar · paha dalam · tulang selangka · belakang lutut.

## Mikro-tingkah laku (tunjukkan, jangan nyatakan)

- Nafas berubah sebelum kata-kata berubah.
- Hesitasi: tangan terapung di udara, belum mendarat — izin yang belum diminta.
- Gerakan terbatal separuh jalan apabila penerima membeku.
- Kekejangan kecil otot apabila sentuhan tepat di tempat yang peka.
- Respons tertunda: badan menjawab beberapa saat selepas sentuhan berlalu.
- kecemasan diri: menarik selimut, membetulkan pakaian, menyorokkan wajah.
- Pembaikan: sentuhan berikutnya lebih lembut; jeda; pandangan mencari pandangan.

## Anti-mekanikal

- Elakkan urutan "lihat–sentuh–reaksi" yang sama berulang; kadangkala reaksi tertunda,
  disalah tafsir atau dibetulkan.
- Rekod perubahan DORONGAN/BREK sebagai keadaan dalaman; prosa tidak perlu menyebut nombor.
- Jangan beri setiap pasangan corak sentuhan yang sama — tangan pekerja ≠ tangan pelajar.
- Ketiadaan sentuhan (terapung, tarik diri, ruang kosong di antara) sama kuat dengan sentuhan.
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/SUARA_DAN_KESELAMATAN_BUNYI_DALAM_ADEGAN_INTIM.md
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_MARKDOWN | SHA256: 10694c4dab67e8bb2eb02a0c10d493473b51cc1ad7080f5c7d66c0cfa7a96567

```teks
# Buku Panduan Ekspresi Suara, Bahasa Bercakap dan Keselamatan Akustik

Vokal dalam adegan intim ialah keadaan watak + tindakan komunikasi + hasil akustik ruang. Ia bukan
meter linear untuk keinginan, persetujuan atau kemuncak. Sistem membezakan:

- perkataan: kata, panggilan nama, permintaan, pengecekkan, jawapan; henti/jeda;
- "Nafas: kadar, kedalaman" tahan/terputus dan pemulihan;
- vocalisasi tanpa kata: bunyi tanpa kata, tertawa, menangis, tercungap atau hum;
- ketenangan: disengaja, ragu, terkejut, tidak terdengar atau tidak berupaya menjawab;
- sisa suara: serak, kering, letih, penurunan volum atau perlu rehat.

Setiap acara mempunyai `sumber_rujukan_watak`, `status_sukarela`, `komunikatif_niat`, `volum`,
`padang_anjakan`, `warna_suara_anjakan`, `keadaan_nafas`, `kebolehlaksanaan`, `pendengar_tafsiran`, `persetujuan_link`
dan `kesan_selepas`. Makna `status_sukarela: tidak_diketahui` tidak boleh diteka daripada bunyi.

## Keutamaan

1. HENTI/DITARIK_BALIK/PAIN/KETIDAKPASTIAN;
2. pengecekkan dan jawapan khas terhadap aktiviti;
3. keboleh-dengaran dan salah faham;
4. emosi/karakter;
5. estetika prosa.

Jika muzik, hujan, dinding, pintu, bantal atau jarak menutup suara, sistem mesti mengubah posisi,
volum atau kaedah komunikasi sebelum meneruskan. Isyarat bukan lisan hanya digunakan jika telah
dipersetujui dan masih dapat diperhatikan.

## Anti-mekanikal

- Jangan beri semua watak pola bunyi yang sama atau berdasarkan jantina.
- Jangan bangunkan kenaikan nada secara terus bagi setiap adegan.
- Jangan letakkan onomatope pada setiap detik.
- Jangan mengulang label suara yang sama; pilih perubahan yang sudut pandangan sedar.
- Jangan menyamakan senyap, nafas, tangisan atau bunyi tubuh dengan persetujuan.
- Rekod interupsi, humor, malu, kesedaran diri, proses pemulihan dan perubahan mendadak BREK.
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/KEINTIMAN_DEWASA/TAHAP_PERKEMBANGAN_KEINTIMAN.md
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_MARKDOWN | SHA256: 014e3a9f4ce5b27837fa42453096e615047ef24a9dab7684308ad440c42b28f0

```teks
# Tangga Progresi Intim — 12 Peringkat (Panduan BM)

**Autoriti:** model 12 peringkat kemaraan intim (teknik penulisan standard romantik/erotik;
penulis Nilai cincangan, Bercerita DB) digabungkan dengan enjin DORONGAN-BREK v1.4. Tangga ini
memberi *susunan semula jadi* kemaraan; enjin DORONGAN-BREK memberi *kelajuan dan kebenaran*
setiap langkah. Peringkat boleh dilangkau (pasangan berpengalaman, terlampau terangsang)
atau ditarik balik (BREK) — tetapi lompatan mesti disedari oleh sudut pandangan sebagai lompatan.

## 12 peringkat (mata → tubuh)

1. **Mata ke tubuh** — pandangan pertama yang terlalu lama; menyapu bentuk sebelum
   bertemu mata. Tabu kampung: menunduk segera.
2. **Mata ke mata** — genggaman pandangan; siapa menoleh duluan kalah atau menyelamatkan diri.
3. **Suara ke suara** — nada turun; perbualan menjadi peribadi; jarak fizikal mengecil
   tanpa disedari.
4. **Tangan ke tangan/lengan** — sentuhan pertama yang boleh "tidak sengaja".
5. **Lengan ke bahu** — pemilikan awal; berjalan sebelah-menyebelah.
6. **Lengan ke pinggul/punggung** — menuntut ruang; ilmu pemanis mempercepat di sini
   (jika digunakan — wajib direkod dalam keadaan ilmu).
7. **Mulut ke mulut** — ciuman pertama; titik tidak kembali dari segi sosial kampung.
8. **Tangan ke kepala/rahang** — keintiman memerintah: memegang wajah, mengangkat dagu.
9. **Tangan ke tubuh** — meneroka di bawah kain; kain menjadi sempadan yang dirunding.
10. **Mulut ke buah dada** — kemaraan bercorak tubuh penuh; BREK mesti diperiksa.
11. **Tangan ke kemaluan** — sentuhan intim langsung; persetujuan spesifik-aktiviti
    WAJIB direkodkan sebelum tahap ini (pengesahan akses).
12. **Kemaluan ke kemaluan** — hubungan seksual; fasa fisiologi (kegugupan→puncak→orgasma)
    mengambil alih koreografi prosa.

## Peraturan penggunaan

- **E2–E3:** peringkat 1–7; lompat selepas itu dipintal (pudar) atau diringkas.
- **E5:** semua peringkat boleh ditulis penuh; tetapi tetap pilih — menulis 12 peringkat
  setiap adegan meletihkan; adegan kedua pasangan yang sama boleh bermula di peringkat 7+.
- **Lompatan** mesti berharga: tergesa = keghairahan/berbahaya; melangkau banyak
  peringkat = kuasa, ilmu, atau keputusan yang dibuat lebih awal.
- **Kesetiaan hubungan:** pasangan lama bermula tinggi tangga; hubungan terlarang
  (sepupu, isteri orang) sering berbalik-balik turun-naik — BREK sosial, bukan BREK
  tubuh, menahan di peringkat 6–8 sebelum menyerah.
- Konsisten dengan PANDUAN_SUSUNAN_GERAK_DAN_RUANG_ADEGAN_INTIM.md (ruang) dan
  DEWASA_02_ENJIN_DORONGAN_DAN_BREK.yaml (kelajuan).
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/formula-adegan-seks.md
Keutamaan: P2_KETONJOLAN | Pemilihan: TAJUK_MARKDOWN | SHA256: ba2e9e49be0cd2f00ea98cd5839e883754d281870f22f9ad72cd61f73e6fc5b3

```teks
### 8. Posisi + Peta Anggota
- Setiap posisi ada peta: tangan/kaki/kepala/badan siap di mana
- Capaian sahaja — jangan tangan yang mustahil
- Imbangan — badan melengkung perlukan sokongan
- Perubahan posisi = detik naratif (sebab + reaksi)

### 10. Dialog/Kata Intim per Fasa
- Rintang: formal, praktikal, "pelan", "jangan"
- Bergelut: separa mesra, "hang bau..."
- Terima: mesra, "cantik sangat", "aku tak tahan"
- Penuh: penuh, "jangan berhenti", "kita"
- Lihat: 02_KANON/PANDUAN_WATAK.yaml (skema panggilan) untuk panggilan per fasa

### 11. Pusingan/Orgasma
- Ikut tahap (Rendah=1, Penuh=3+)
- Kawalan pancut: tukar posisi sebelum orgasma
- **Dua kali klimaks (adegan memori sahaja — cth A20 Rozita)**: orgasma fizikal dan emosi jatuh serentak — tubuh pecah, tembok pecah sekali (Habibah menangis SEMASA orgasma, bukan selepas; Halimah menyebut nama yang tak pernah disebut). Klimaks ganda membuat adegan menjadi kenangan Bukan setiap adegan — pencapaian sahaja
- **Naratif maju semasa eksplisit**: fikiran watak semasa penetrasi mesti tentang SEMASA — serpihan tubuh (maksimum 4-5 patah, lihat RENTAK NAFSU). DILARANG "semasa seks dia teringat..." (kilas balik terselindah). Konteks lepas tenun sebelum/selepas adegan sahaja

### 15. Deria Ruang & Keadaan Tubuh
- ≥2 elemen ruang berperanan (bantal, birai, dinding, langsir) — lihat panduan-deria-ruang.md §7
- Bunyi per ruang (katil berdecit, kipas, hujan) — lihat §8 + §9
- Cahaya ikut waktu (lampu minyak, subuh kelabu) — lihat §6 + §9 (waktu vs adegan seks)
- Vokal watak (tahan/lepas/erangan/desahan) — lihat §9 profil vokal per watak
- **Keadaan tubuh progresif** (basah→tegang→mengkar→berpeluh→bergetar→orgasma→lembik) — lihat §10
- **Variasi per watak** (Nek Odah menopaus kering, Rozita mudah basah, Halimah lambat, Maggie terkawal) — lihat §10
- **Kesan selepas** (tanda kulit, bau gabungan, pakaian kusut, aksesori tertinggal) — lihat §10

### 16. sudut pandangan (Bergilir per Fasa) + Perubahan Kamera

**sudut pandangan bergilir per fasa:**
- Pendekatan: sudut pandangan watak yang didatangi
- Inti: sudut pandangan Nazri
- Selepas penjagaan: sudut pandangan watak

**Perubahan Kamera — PRINSIP KRITIKAL:**

Kamera tidak boleh tertinggal pada Nazri sahaja. Apa yang watak penerima rasa ialah separuh dari adegan. Tanpa itu, seks menjadi katalog tindakan Nazri, bukan pengalaman dua tubuh.

**Kamera = bahagian tubuh yang menyentuh/menerima.** Setiap watak ada "kamera" berbeza — bahagian tubuh yang menjadi lensa pembaca:

| Watak | Kamera | Apa dikamera | Tunjuk saiz melalui |
|---|---|---|---|
| Rozita | Tangan (genggam) | Apa tapak tangan rasa | Jari tak bertemu, perbandingan dengan suami |
| Nek Odah | Mulut + tangan | Apa mulut/tapak rasa | Penuh di mulut, berat di tapak |
| Amirah | Dalaman (ruang) | Apa rasa di dalam | Ruang dipenuhi, ruang berkembang |
| Halimah | Kulit + berat | Apa kulit rasa | Berat di atas, tekanan di perut |
| Maggie | Visual + tangan | Apa mata/tangan lihat | Mata lihat, tangan ukur — berpengalaman |
| Sophia | Dalaman + visual | Apa rasa + nampak | Rasa penuh, nampak dari atas |
| Habibah | Kulit + bunyi | Apa kulit/telinga rasa | Geselan, lebar, bunyi tubuh |
| Claris | Tahan → lepas | Apa ditahan sebelum lepas | Saiz = apa tubuh tak boleh tahan |
| Naimah | Dalaman + ibu | Apa rasa selepas bersalin | Pernah ada, kini kosong, kini penuh semula |

**Peraturan perubahan kamera:**
1. **Bila sudut pandangan = watak penerima:** kamera di DALAM tubuh mereka — apa rasa di ruang dalaman, di dinding faraj, di perut, di peha. Bukan nampak Nazri dari luar.
2. **Bila sudut pandangan = Nazri:** kamera boleh nampak respons watak penerima (tubuh, muka, bunyi) tetapi TIDAK boleh rasa apa mereka rasa. Tunjuk respons mereka dari luar.
3. **Perubahan kamera = perubahan fasa:** pendekatan (kamera watak penerima) → inti (kamera Nazri atau bergilir) → jagaan selepas (kamera watak penerima). Setiap perubahan ialah detik naratif.
4. **Jangan tertinggal di satu kamera lebih dari satu fasa** — jika pembaca lupa watak penerima wujud, kamera tertinggal.
5. **Kamera boleh bergilir dalam satu fasa** — satu perenggan Nazri nampak, perenggan seterusnya watak penerima rasa. Ini bukan pecah sudut pandangan — ini kamera bergilir dalam fasa yang sama (pilihan 3: sudut pandangan bergilir per fasa).

**Contoh perubahan kamera (Rozita, A7):**
- Perenggan 1 (sudut pandangan Rozita): Tangan menggenggam. Jari tak bertemu. Tapak rasa penuh. *Lain dari yang dia kenal.* — KAMERA: tangan Rozita
- Perenggan 2 (kamera beralih ke Nazri): Nazri tangan di pinggangnya. Tarik sedikit. Masuk. — KAMERA: tindakan Nazri, dilihat dari luar
- Perenggan 3 (kamera kembali ke Rozita): Rozita rasa ruang dicipta semula. Penuh. Denyut di dinding dalaman. — KAMERA: dalaman Rozita

**Tujahan/Dayungan — irama ayat = irama tubuh:**
- Pantas: ayat pendek, potong. "Masuk. Keluar. Masuk."
- Perlahan: ayat panjang, mengalir. "Dia masuk perlahan, dan setiap inci dirasa — bukan inci yang diukur, tetapi inci yang dirasa — sehingga berhenti di satu tempat yang dalam."
- Bercampur: perlahan → pantas → berhenti. Irama ayat berubah = irama tubuh berubah.
- Tubuh respons: pinggang terangkat, peha terbuka, tangan cenggam — bukan "dia menujah" berulang.
- Bunyi: kulit bertemu kulit, nafas, katil — rentak yang pembaca dengar.

**Saiz — tunjuk tanpa beritahu (jangan guna "besar/panjang/tebal" sebagai label):**
- Jari tak bertemu = tebal
- Dua tangan = panjang
- Berat di tapak/mulut/ruang = saiz
- Perbandingan senyap (Rozita ada suami, Maggie ada pengalaman) = luar biasa untuk watak ini
- Ruang dipenuhi, ruang berkembang = saiz dari dalaman (Amirah, dara)
- Denyut di tapak/dinding = hidup, saiz cukup besar untuk rasa denyut

## Tingkat Keintiman (Panggilan Maju)

| Fasa | Watak→Nazri | Nazri→Watak |
|------|-------------|------------|
| Rintang | "Nazri/budak tu/dia" | "Kak Ita/Mak/Habibah" |
| Bergelut | "Rie" | "Ita/Mah" |
| Terima | "Sayang" | "Sayang/Mah berdua" |
| Penuh | "Abang" | "Sayang" |

Perkataan berat ("cinta"/"sayang") hanya di fasa penuh.

## Larangan Ulang
Rekod apa sudah dipakai per watak. Jangan ulang:
- Posisi sama
- Urutan sama
- "Cenggam serpai" sama
- Peralatan sama
- Elemen deria sama
Setiap adegan mesti berbeza.
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/sistem-klimaks.md
Keutamaan: P2_KETONJOLAN | Pemilihan: TAJUK_MARKDOWN | SHA256: 83bb2f553eb6c85369d7af441ae7cd6259a423cbcf423006b5dbddf62281c6f3

```teks
## Prinsip Teras

1. **Setiap watak mempunyai jenis orgasma dominan** — tetapi boleh berubah mengikut konteks (emosi, waktu, pasangan, pusingan ke berapa).
2. **Jenis orgasma mencerminkan watak** — seorang yang cemburu klimaksnya berbeza dari seorang yang menyerah.
3. **Orgasma bukan hanya fizikal** — ia ialah momen paling telus, momen di mana topeng jatuh dan tubuh bercakap tanpa kebenaran mulut.
4. **Tulis orgasma sebagai deria, bukan sebagai katalog** — bukan "dia menggeletar dan menjerit," tetapi apa yang dia rasa, dengar, cium, rasa dalam momen itu.

---

## Jadual Ringkas

| Jenis | Watak | Ciri Utama | Tempoh | Fasa Lembap |
|------|-------|-----------|--------|-------------|
| Ledakan | Rozita | Mendadak, pecah, 3-5 kontraksi | 5-10 saat | Jatuh, lemas |
| Ombak | Habibah | Berirama, berulang, 5-8 kontraksi | 15-30 saat | Mengalir, sisa |
| Senyap | Nek Odah | Tiada bunyi, dalaman, kaku | 5-8 saat | Senyap, tidak buka mata |
| Bertalu | Rozita (Prolog II) | Bertubi-tubi, tiada rehat, 4-10+ orgasma | 1-3 minit | Total, kebas |
| Perlahan-Menghadap | Habibah (akhir) | Dibina perlahan, satu orgasma sangat dalam | 30 saat-1 minit | Mengalir, sangat perlahan |
| Tahan-Berhenti | Nazri (diri) | Tahan sengaja, lepas sangat kuat | 30 saat-2 minit tahan | Gemetar sisa, kebas |
| Perlahan-Menghadap (Bendungan Pecah) | Halimah | Bendungan dosa pecah perlahan, air mata + orgasma serentak | 1-2 minit | Tangis, bersalah + lega bercampur |
| Ledakan | Maggie (UK) | Kawalan elegan pecah mendadak, kembali tenang cepat | 5-10 saat | Senyum, tenang, tangan di dada |
| Ombak | Sophia (UK) | Identiti retak perlahan, berlapis, puitis | 15-30 saat | Senyum malu, tangan tutup muka |
| Tahan-Berhenti | Amirah (UK) | Manja menahan kerana malu, lepas dengan kejutan | 30 saat-2 minit tahan | Peluk bantal, malu |
| Bertalu | Angela (UK) | Matang, dominan, tubuh menuntut, tiada rehat | 1-3 minit | Senyum puas, tangan lepas perlahan |
| Senyap | Yuki (UK) | Minimalis, tenang, gemetar halus hampir tidak kelihatan | 5-8 saat | Senyap, senyum kecil, tangan di hati |
| Perlahan-Menghadap | Roslina (UK) | Tegas rasmi, Kelantan pecah perlahan, formal runtuh | 30 saat-1 minit | Kembali formal, mata lembut |
| Ledakan | Claris (UK) | Muda, intens, tidak terkawal bila akhirnya pecah | 5-10 saat | Dingin, bangun, pakai baju cepat |
| Perlahan-Menghadap | Natalie (UK) | Dingin, dikira, perlahan dan terkawal, mata tidak berkelip | 30 saat-1 minit | Senyap, bangun, pergi — tidak tengok |

---

## Peraturan Penggunaan

1. **Jangan tukar jenis orgasma watak tanpa sebab naratif.** Rozita ledakan, Habibah ombak — ini ialah tanda tangan tubuh mereka. Tukar hanya jika emosi atau konteks berubah secara mendadak.
2. **Orgasma boleh bercampur.** Habibah boleh bermula ombak dan berakhir perlahan-menghadap. Rozita boleh bermula ledakan dan menjadi bertalu. Tetapi jenis dominan kekal.
3. **Tulis orgasma sebagai deria, bukan sebagai katalog.** Bukan "dia menggeletar dan menjerit." Apa yang dia rasa? Apa yang dia dengar? Apa yang dia cium? Apa yang dia nampak?
4. **Orgasma ialah momen paling telus.** Dalam orgasma, topeng jatuh. Mulut tidak boleh kawal apa yang keluar. Tubuh bercakap tanpa kebenaran. Tulis momen itu — momen di mana watak tidak boleh berbohong.
5. **Jagaan selepas selepas orgasma berbeza mengikut jenis.** Ledakan = keletihan, perlu pegang. Ombak = kepenuhan, perlu peluk. Senyap = tidak mahu dipegang, perlu senyap. Bertalu = kebas, perlu urut. Perlahan-menghadap = mengalir, perlu tinggal di dalam. Tahan-berhenti = gemetar, perlu didekap.

---

*Fail ini dirujuk oleh: `01_panduan/sistem-*.md (8 fail sistem)` §adegan-seks, `06_BAHAN_RUJUKAN/SENI_PENCERITAAN/panduan-penulisan-prosa.md` §orgasma, `06_BAHAN_RUJUKAN/SENI_PENCERITAAN/panduan-kemahiran.md` §eksplisit*
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/panduan-pakaian.md
Keutamaan: P2_KETONJOLAN | Pemilihan: TAJUK_MARKDOWN | SHA256: d137d43b3b695b1ef4804f458d7c880042a5d2ad7f1dd60284f320b521e9f9f2

```teks
### 6.1 Pakaian Dalam Per-Watak

> **Peraturan asas**: Pakaian dalam mesti sepadan dengan ekonomi watak. Isteri penjual ikan memakai seluar dalam kapas biasa, bukan renda satin. Anak Dato' memakai bra pastel pereka, bukan bra kapas murah Korset hanya untuk watak kaya yang menjaga imej (Maggie, Mariana). Bikini hanya untuk watak London yang berdekatan kolam/pantai.

#### Kampung Jitra

| Watak | Bra | Seluar Dalam | Lain | Ekonomi Refleksi |
|---|---|---|---|---|
| **Nek Odah** | Bra kapas putih (tiada underwire, tiada renda) — longgar, praktikal | Kapas putih biasa — longgar, kapas nipis | Baju tidur kapas nipis (putih/kuning pudar) | Miskin — tiada perhiasan, tiada keinginan untuk perhiasan |
| **Halimah** | Bra kapas putih (tiada underwire) — mungkin tiada bra di rumah | Kapas putih biasa — kapas, tiada renda | Baju tidur kapas (hijau pudar) | Miskin + warak — tiada usaha menarik, tiada belanja untuk diri |
| **Rozita** | Bra kapas biasa (murah, mungkin ada satu dua berwarna murah — hitam/kuning_air) | Kapas biasa — mungkin ada satu dua berwarna (murah) | Tiada baju tidur khas — baju rumah jadi baju tidur | Miskin — tetapi masih ada sedikit usaha (bra berwarna) |
| **Habibah** | Bra kapas putih (warak, kemas) — tiada renda, tiada underwire | Kapas putih biasa — kemas, bersih | Baju tidur kapas (putih) — warak | Sederhana-miskin + warak — bersih, kemas, tiada perhiasan |
| **Naimah** | Bra kapas (sederhana, mungkin ada satu bra berwarna) | Kapas biasa (sederhana) | Pakaian tidur kapas biasa | Sederhana — ada sedikit, tiada mewah |
| **Suraya** | Bra kapas/poliester (kemas, praktikal) | Kapas/poliester biasa — kemas | Pakaian tidur kapas nipis | Sederhana — guru, kemas praktikal |
| **Wahida** | Bra kapas (murah, mungkin hadiah) | Kapas biasa (murah) | Pakaian tidur kapas (lusuh) | Miskin — tiada belanja, mungkin bra hadiah |

#### London

| Watak | Bra | Seluar Dalam | Bikini/Korset | Ekonomi Refleksi |
|---|---|---|---|---|
| **Nazri** | Pakaian dalam kapas (murah) / kain pelikat (dalam rumah) | Peninju kapas | Tiada bikini, tiada korset | Miskin→Kaya tersembunyi — pakaian dalam tetap murah walau kaya |
| **Maggie** | Bra renda satin (dengan struktur bawah, kualiti tinggi) — warna hitam, merah hati | Pakaian dalam renda satin (bentuk bikini potong, tong untuk majlis) | **Bikini** (satin, elegan — untuk kolam/pantai**Korset** (alat penstabil pinggang, dipakai di bawah blazer kerja — untuk mengawal postur dan bentuk tubuh) | Kaya-profesional — pakaian dalam untuk diri sendiri, bukan untuk tunjuk |
| **Sophia** | Bra sutera/kapas lembut (tiada underwire, semula jadi) — pastel, putih | Seluar dalam kapas/sutera (lembut, semula jadi) | **Bikini** (mudah, kelas tinggi — bukan rentetan, bukan ketat — sutera/kapas, warna pastel) | Kaya-tidak-dipamer — kualiti tanpa menjerit, semula jadi |
| **Amirah** | Bra pastel katun (merekalah — manja, belanjaan ayah) | Seluar dalam pastel katun (merekalah, manja) | **Bikini** (kapas, manja — untuk kolam kelab, bukan mencolok) | Kaya-anak-orang — beg pereka juga di pakaian dalam |
| **Mariana** | "Tambahkan satin (pereka, berenda) — hitam, merah" | Seluar dalam renda/satin (tong, pereka) | **Bikini** (pereka, ketat, dipamer — untuk resort/lawa). **Korset** (di bawah kebaya majlis — menonjolkan buah dada, mengikat pinggang) | Kaya-dipamer — pakaian dalam juga dipamer, mewah penuh |
| **Claris** | Renda tolak-naik (trendi, ketat) — hitam, merah, neon | Seluar dalam renda (trendi, ketat — tong, potongan bikini) | **Bikini** (ketat, mencolok — mahu dilihat) | Kaya-anak-orang — pakaian dalam = senjata sosial |
| **Angela** | Bra kapas penyokong kuat (praktikal, 38DD — penyokong penuh) | Seluar dalam kapas (praktikal, kemas) | Tiada bikini (bukan keutamaan). Tiada korset (praktikal) | Kaya-profesional — tiada drama, tiada pamer |
| **Roslina** | Bra kapas/sutera "Salin (sederhana, kemas) — putih, kuning air" | Seluar dalam kapas (kemas, sederhana-atas) | **Bikini** (sederhana, kemas — untuk pantai keluarga) | Kaya-profesional — kemas, tidak mencolok |
| **Natalie** | Bra kapas kemas (kualiti baik, tiada jenama mencolok) — putih, hitam | Seluar dalam kapas (kemas, kualiti baik) | **Bikini** (mudah, tidak mencolok — hitam/putih) | Kaya-tidak-dipamer — pakaian dalam juga dikira, tidak menarik perhatian |
| **Yuki** | Bra kapas minimalis (Jepun, mudah, kualiti baik) — putih, kelabu | Seluar kapas (minimalis, ringkas) | **Bikini** (mudah, minimalis — satu warna) | Sederhana-pelajar — minimalis Jepun, tiada hiasan |
| **Marcus** | Peninju ringkasan (merekalah — mahu nampak jenama) | Pereka seluar dalam | **Bikini potong** (trendi, mahu nampak) | Kaya-dipamer (mahu) — pakaian dalam juga mahu dipamer |

### 6.3 Siapa Tanggal — Kuasa & Psikologi

- **Watak tanggal sendiri** = kawalan, pilihan, autonomi (Maggie, Sophia, Natalie, Nek Odah)
- **Pasangan tanggal** = kebergantungan, manja, atau menyerah kawalan (Amirah, Halimah bila Nazri bantu)
- **Bergilir** = dinamik kuasa berubah (Rozita: kadang sendiri, kadang Nazri; Claris: marah = sendiri kasar, terima = Nazri perlahan)
- **Urutan cepat** = tergesa-gesa, marah, atau tiada ritual (Rozita dengan Lokman, Claris marah, Naimah)
- **Urutan perlahan** = ritual, hormat, mahu diyakinkan (Halimah, Habibah, Maggie sengaja)
- **Berhenti di lapisan** = mahu diyakinkan, bukan ditelanjangi (Halimah — berhenti di setiap butang)

### 6.4 Kain & Bunyi

- **Renda**: bunyi halus, rasa mewah, bayang-bayang corak. Klik logam halus di tali.
- **Kapas**: senyap, lembut, kasual. Pam kapas bila tali dilepaskan (bukan klik).
- **Sutera/Satin**: licin, sejuk pada kulit, mengalir. Berdesir licin. Klik logam halus.
- **Poliester (abaya)**: berdesir kuat, licin, berbunyi bila jatuh. Kontras dengan kehangatan tubuh.
- **Batik**: tegap, corak, budaya — menanggalkan batik = menanggalkan akar.
- **Kain bulu**: berat, kemas, berdesir berat — menanggalkan kain bulu = menanggalkan kawalan.
- **Sifon**: paling lembut, hampir senyap, mengalir — tiada halangan.
- **Korset**: butang kecil dibuka satu-satu — klik berterusan, lambat, kawalan bentuk runtuh perlahan.
- **Bunyi umum**: zip turun (logam), tali bra terlepas (klik logam atau pam kapas), kain jatuh ke lantai (berdesir), butang dibuka (klik halus). Bunyi ini ialah detik dalam adegan.

### 6.5 Pakaian Yang Tinggal

- Kadang lebih intim bila SEBAHAGIAN masih dipakai — baju yang digulung ke atas, seluar dalam yang ditarik ke tepi (bukan ditanggalkan). Ini menandakan tergesa-gesa, atau sempadan yang separa jatuh.
- **Bra yang tinggal** — ditolak ke atas (bukan ditanggalkan), buah dada terdedah tetapi bra masih di leher. Tergesa-gesa, tidak sempat.
- **Seluar dalam yang ditarik ke tepi** — bukan ditanggalkan. Akses terus ke faraj tanpa menanggalkan. Cepat, tersembunyi, berisiko.
- **Tudung yang masih di kepala** — bila badan telanjang tetapi tudung kekal. Kontradiksi: warak di kepala, telanjang di bawah. Halimah mungkin — tidak sanggup menanggalkan tudung walaupun badan terdedah.
- **Kain yang diangkat, bukan dibuka** — kain batik diangkat ke pinggang, bukan ditanggalkan. Cepat, praktikal, kampung.

---
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/panduan-deria-ruang.md
Keutamaan: P2_KETONJOLAN | Pemilihan: TAJUK_MARKDOWN | SHA256: 63b2b68b95786b37385d29c49ec6293556241f6a5b7ab2567384c47d73f5a5d8

```teks
### Naimah
- **Bau**: susu bayi + bedak bayi + sabun biasa
- **Sentuh**: kulit lembut pasca-bersalin, perut masih lembut
- **Bunyi**: diam, nafas cepat, buaian berbunyi
- **Ruang**: bilik = buaian + lampin + botol susu (keibuan/risiko)

### Rumah Naimah
- Buaian + lampin + botol susu → keibuan, risiko (anak mungkin bangun)
- Bau susu + bedak bayi → lembut, "ibu"

### Profil Vokal per Watak (Semasa Intim)

Setiap watak ada jejak vokal tersendiri semasa intim — bagaimana mereka bersuara, bila senyap, bila lepas. Ini BUKAN katalog "mengerang" generik — setiap watak berbeza.

**Nek Odah** — terkawal, arahan:
- Suara rendah, terkawal, tidak naik walaupun berahi. Arahan, bukan desahan: "Pelan." "Dok sini."
- Bila orgasma: nafas pendek, tetapi senyap. Mata tertutup, bibir tertekan.
- Bunyi tanda: nafas melalui hidung, pendek, terkawal. Seolah dia masih guru walaupun tubuh berahi.

**Rozita** — tahan, gigit, pendek:
- Tahan bunyi — gigit bibir, muka ke tilam, tangan ke mulut. Suami di rumah sebelah.
- Bila lepas: "Lelaki..." — satu kata, bukan ayat. Nafas cepat, pendek, terputus.
- Bunyi tanda: kipas berdecit menutup erangan. Bila kipas mati, dia tahan lebih kuat.
- Evolusi: awal = senyap sepenuhnya; kemudian = "Lelaki..." sebagai pengakuan; penuh = erangan pendek, tetapi masih kawal.

**Habibah** — erangan KUAT, vokal bebas:
- Erangan dan desahan kuat — tubuh bersuara, vokal bebas. Tidak tahan, tidak gigit.
- "Ah..." panjang, naik bila orgasma. Abaya berdesir bila bergerak — bunyi kain = bunyi dia.
- Bunyi tanda: abaya berdesir, katil berdecit kuat (sebab dia bergerak lebih), nafas panjang.
- Risiko: erangan boleh didengar Rozita di rumah sebelah → cemburu (S08).
- Pagi selepas: minta maaf kepada Nek Odah kerana erangan mengganggu — "Nek... maaf. Malam tadi saya kuat sangat."

**Halimah** — menangis senyap, nafas tertahan:
- Menangis senyap — bukan erangan. Nafas tertahan, bibir gemetar. "Mak..." patah, bukan berahi.
- Bila orgasma: nafas cepat, tetapi mata basah. Tangis + berahi bercampur — suara pecah.
- Bunyi tanda: tasbih jatuh ke lantai (berdenting), kain terselak (geseran), azan dari masjid (ironi).
- Evolusi: awal = menangis; tengah = nafas tertahan; kemudian = "Rie..." lembut (bukan "Mak").

**Maggie** — kotor bercakap, terkawal, Bahasa inggeris:
- Bercakap jelas dalam bahasa Inggeris — terkawal, strategik. "Lambatkan sedikit." "Belum lagi." "Kamu anak baik."
- Bila mengalami orgasme: suara meningkat, tetapi masih dalam bahasa Inggeris — 'Ya.' Ya. jangan henti."
- Bunyi tanda: mesin kopi (pagi selepas), kereta (datang/pergi), sofa kulit berbunyi (geseran).
- Evolusi: awal = kawal penuh; kemudian = "cinta" lepas; penuh = suara pecah, kawal runtuh.

**Sophia** — berani, keras, berkelas:
- Kuat — tidak tahan, tidak kawal. "Ya!" "Lebih!" Pengakuan, bukan desahan.
- Bila orgasma: kuat, panjang, tidak malu. Suara aristokrat pecah jadi naluri asas.
- Bunyi tanda: rambut merah di bantal, katil berdecit kuat, cermin (kalau ada).
- Evolusi: awal = tegas tetapi terkawal; kemudian = keras; penuh = rapuh, 'jangan pergi' berbunyi senyap.

**Claris** — tahan awal, vokal kemudian:
- Awal: tahan, senyap, gigit bibir. Maruah — tidak mahu tunjuk dia mahu.
- Kemudian: mula lepas — erangan pendek, terkejut sendiri ("Oh..."), kemudian lebih bebas.
- Bunyi tanda: kain kusut, tangan cenggam bantal (seperti Rozita), tetapi bila terima — tangan lepas.
- Evolusi: Rintang = senyap; Bergelut = "Oh" terkejut; Terima = erangan pendek; Penuh = bebas, tetapi masih sedar.

**Naimah** — diam, nafas cepat:
- Diam — nafas cepat, tangan cengkam. Bukan tahan (seperti Rozita), tetapi semula jadi senyap.
- Bila orgasma: nafas pendek, cepat, bibir terbuka, mata terbeliak.
- Bunyi tanda: buaian berbunyi (kalau bayi di bilik), lampin/kain lembut, susu basah.

**Nazri** — senyap, ilmu, nafas:
- Senyap — fokus pada watak, bukan diri. Nafas amal (tarik, tahan, hantar) sebagai irama.
- Bila orgasma: nafas pendek, gigi tertekan, tangan kuat. Suara keluar hanya bila bisik: "Pelan." "Tunggu."
- Bunyi tanda: nafas berirama (amal), tangan di kulit (geseran), minyak urut (buih).

### Progresi Keadaan Tubuh (Urutan Semula Jadi)

**Tahap 1 — Rehat (sebelum sentuhan):**
- Kulit suhu biasa, kering
- Puting lembut, rata
- Faraj kering atau sedikit lembap
- Otot santai, tidak tegang
- Nafas normal, sekata

**Tahap 2 — Bangkit (sentuhan awal, pendekatan):**
- Kulit mula hangat — telinga, leher, dada
- Puting mula menegang — perlahan, kadang tidak sedar
- Faraj mula lembap — pembasahan awal, belum basah
- Otot mula tegang — perut, peha
- Nafas lebih dalam, sedikit cepat
- Meremang — lengan, paha, belakang (geosebumps)
- Bergetar halus — peha, bibir (penantian)

**Tahap 3 — Naik (pendekatan ke inti, eskalasi sentuhan):**
- Kulit panas — bahang di dada, leher, pipi
- Puting tegang penuh — tegas, menonjol
- Faraj basah — pembasahan penuh, bibir faraj mengembang
- Kelentit timbul, membengkak (mengkar)
- Otot tegang — perut ketat, peha rapat, pinggang melengkung
- Berpeluh mula — di dahi, leher, lipatan dada
- Nafas cepat, pendek, kadang tertahan
- Kemerahan — muka, dada, leher kemerahan (nampak pada kulit sawo matang / pucat)
- Bibir basah — dijilat, digigit, kembang

**Tahap 4 — Orgasma (puncak):**
- Kulit sangat panas — bahang penuh, peluh di seluruh tubuh
- Puting keras — paling tegang, sensitif
- Faraj sangat basah — basah melimpah, mengemut (kontraksi)
- Kelentit paling bengkak — penuh, sensitif
- Otot mengejang — perut, peha, lantai pelvik — kontraksi pra-orgasma
- Berpeluh lebat — dahi, dada, belakang, paha, lipatan
- Nafas terputus — cepat, pendek, tertahan, kemudian lepas
- Tubuh menegang sepenuhnya — kemudian rebah
- Kemerahan penuh — muka, dada, seluruh tubuh
- Bergetar — peha, tangan, seluruh tubuh (getar orgasi)

**Tahap 5 — Selepas (post-koital):**
- Kulit sejuk perlahan — peluh mengering, angin terasa
- Puting melembut — perlahan, masih sensitif
- Faraj masih basah — basah berkurang, tetapi masih lembap
- Otot lembik — lemah, santai, rebah
- Berpeluh kering — kulit licin menjadi melekit
- Nafas kembali normal — perlahan, dalam
- Tanda — calar kuku, tanda gigit, tanda hisapan, tanda cengkaman
- Bau — gabungan peluh, cecair berahi, minyak urut, parfum, kopi
- Merah pudar — kemerahan reda, kulit kembali warna asal
```

## SUMBER RUJUKAN: 06_BAHAN_RUJUKAN/SENI_PENCERITAAN/penyemak-adegan-intim.md
Keutamaan: P2_KETONJOLAN | Pemilihan: PENUH_MARKDOWN | SHA256: 9deb6011d194aedd895a84e4aa7f6e35c9d99c9c04b2c17d24095fbfaf4d2448

```teks
---
nama: penyemak-adegan-intim
keterangan: "Kesinambungan Validator — rekod hidup apa yang sudah dipakai per watak dalam adegan intim (posisi, akta, cara mula, panggilan, jagaan selepas, imej tunjang, benih). Dibaca SEBELUM jana adegan intim baharu; dikemas kini SELEPAS adegan diluluskan. Bunuh tampalan sebelum berlaku. Keputusan pengguna 16 Sep 2026 (cadangan 3)."
---

# Kesinambungan Validator — Larangan Ulang per Watak

> **Cara guna**: (1) SEBELUM jana adegan intim — baca baris watak terlibat; apa yang dah dipakai = LARANGAN ulang (atau perlu variasi jelas). (2) SELEPAS adegan intim diluluskan — tambah adegan baharu ke baris watak. Kemas kini ikut PERATURAN KEMAS KINI (INDEKS-PENCETUS, INDEKS, skema panggilan PANDUAN_WATAK.yaml jika perlu)

**Prinsip**: adegan seks watak sama TIDAK boleh ulang — pembeza ikut formula (peralihan kuasa, tujuan, EMPAT, ritual, taruhan). Fail ni rekod, bukan panduan; panduan di formula-adegan-seks.md.

## Format entri

`[unit] akta/posisi | cara mula | panggilan | jagaan_selepas | imej tunjang | konflik dalaman | benih`

## Nazri × Nek Odah (P1)

- P1: sekatil (peluk belakang) | arahan Nek Odah (menuntun) | "Ayie"/"Rie" | tinggal penuh, ritual botol | pelita/tikar pandan | ilmu vs nafsu | S02 "lubang lain"
- P1: mandi + anal | ritual mandi (menuntun) | "Ayie" | jagaan bersama | air + sabun | — | S02

## Nazri × Rozita (P1, P4)

- P1: jilat→orgasma→henti (suis padam) | arahan orang ketiga (Nek Odah suruh baring) | "Kak Ita"→"Ita" | gegas (teh, balik cepat — takut suami) | suis lampu | dosa vs dahaga | S03 teh, S04 suis suami
- P4 A20: seks memori (makan malam perpisahan) | rindu/perpisahan | "Ita" | tinggal (malam terakhir) | lampu dapur | perpisahan vs milik | "Ingatan benih Bab02+ kilasan balik"

## Nazri × Halimah (P1, P5)

- P1: peluk, buah dada hangat | sentuhan tak sengaja | "Mak" | gegas teruk | dinding doa | anak vs lelaki | S01
- P5 A23: peluk dari belakang (kenduri) | momen (doa selamat) | "Mak" | berpaling cepat | bau kuih/kelapa | ibu vs perempuan | —

## Nazri × Habibah (P3)

- P3: — | — | "saya" (hormat) | menangis senyap→mintak maaf Nek Odah | abaya berdesir | rasa hidup vs salah | S08 (erangan dengar Rozita)

## Nazri × Naimah (P5)

- P5 A22: peluk lebih lama | momen (doa selamat) | — | berpisah cepat | buaian lampin | ibu vs kesepian | benih (peluk lebih lama dari biasa)

## Nazri × Maggie (IM2+)

- IM2: tab mandi (orgasma tanpa disentuh) | — | — | — | air vanila | — | S28, S29 penunduk
- IM3: — | — | — | — | — | — | —

## Nazri × Sophia (IM3+)

- IM3: — | — | — | — | — | — | —

## Nazri × Claris / Natalie / Roslina / Amirah / Mariana / Angela / Yuki

- (tiada adegan intim diluluskan setakat ni — isi bila ada)

## Tiga (Maggie+Sophia, IM3+)

- IM3 A39: — | — | — | jagaan selepas 3-hala | — | Maggie vs Sophia kompetisi | —

---

## Kemas kini terakhir: 16 Sep 2026 (dicipta semasa lulus cadangan enjin; rekod isi belakang dari unit terkunci P1-P6 + arkib IM)

> **Nota isi belakang**: entri atas dirumuskan dari plot/prosa terkunci. Bila IM2-IM15 ditulis semula, kemas kini baris sebenar. Jangan percaya rekod lama IM (arkib) sebagai kanon — rujuk unit terkunci sahaja.
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK/WATAK-001_NAZRI.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: a5fdbc1e73ef631b5539eb5684ea0bb528a83378d1346a89fb3122db7c489cb2

```teks
watak.fizikal_intim:
  zakar: '6.5 inci, tebal, urat menonjol, mampu keras lama + beberapa kali (istilah DBP: zakar)'
watak.kelahiran_tarikh: '1977-09-29'
watak.nama_penuh: Nazri
watak.panggilan:
  dialog_dengan_protagonis: — (dia protagonis)
  dialog_umum: Nazri / Rie / Ayie / Abang Rie (mengikut siapa)
  intim: —
  kepada_protagonis: —
  naratif: Nazri
watak.psikologi_intim:
  brek_asas: hormat ibu & agama; takut rosakkan rumah
  dorongan_potensi: ilmu penunduk, ilmu pemanis, aura protagonis
  dorongan_yang_membuka: — (dia pencetus)
  keperluan_batin: nak mahir; nak wanita puas; nak rasa diterima sebagai lelaki
  moral_dilema: ilmu vs dosa; kasih keluarga vs dahaga yang dia sendiri nyalakan
  peraturan_seks: ikut peraturan wanita (pancut luar jika subur / takut). Pelbagai pusingan. Penjagaan selepas wajib
  tabu: seks dengan nenek, kemudian ibu, kakak, tunang abang
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK/WATAK-006_NAIMAH.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: e2a90b5ecce784a448739ac49d44fc0ea3fb332bf09c6598f1d55593f73420f1

```teks
watak.kelahiran_tarikh: '1967-05-15'
watak.nama_penuh: Naimah
watak.panggilan:
  dialog_dengan_protagonis: Kak Naimah
  dialog_umum: Kak Naimah
  intim: —
  kepada_protagonis: Rie
  naratif: Naimah
watak.perancangan_intim:
  adegan_kunci_dirancang: peluk lebih lama; laluan penuh kemudian
  cara_pendekatan: momen; Nazri sediakan panggung
  lokasi_seks: rumah sendiri (risiko suami)
  orientasi_seks: heteroseksual
  seks_dibuka: 28
watak.psikologi_intim:
  brek_asas: kakak kandung; suami
  dorongan_potensi: suami kaki judi, kurang melayan; kesepian
  dorongan_yang_membuka: peluk lebih lama (doa selamat)
  keperluan_batin: rasa diingini oleh lelaki yang setia
  moral_dilema: 'ibu vs kesepian (dari kesinambungan: ''ibu vs kesepian'')'
  peraturan_seks: subur → pancut luar
  tabu: hubungan sedarah kakak-adik (diluluskan kontrak)
watak.stabil_rupa:
  bentuk_tubuh: tegap
  buah_dada: C
  dinamik_tubuh_per_fasa: umur 28→32
  punggung: sederhana
watak.suara_penanda:
- loghat Kedah
- penyabar
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK/WATAK-009_SALINA.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 020ee29ee1fdd7607542db92c9abfd8e7c0ec580fac047ca794730095af84de3

```teks
watak.kelahiran_tarikh: '1986-08-14'
watak.nama_penuh: Salina
watak.peranan:
- anak tiri Naimah
```

## SUMBER RUJUKAN: KONTEKS_DALAM_PERMINTAAN
Keutamaan: WAJIB_P0 | Pemilihan: SELURUH_KANDUNGAN_PERMINTAAN | SHA256: be83c4e7eeedb0cc21f9ce6c7d51b7344f5cffd8ad0f4fb4611906f8b3ee60d4

```teks
keadaan_masuk: Malam di rumah Naimah. Salim tiada. Salina tidur. Bayi tidur.
kedudukan_draf: Ujian enjin sahaja — di luar kanon. Tiada arc Bab I yang diluluskan lagi.
rangkaian_detik:
- PELUK
- BUKA
- POSISI-1
- POSISI-2
- KLIMAKS-NAIMAH
- KLIMAKS-NAZRI
```


## Format respons dalam perkataan

Had bagi SELURUH respons, termasuk metadata, ialah 800 PERKATAAN. Peruntukkan sehingga 680 patah perkataan untuk prosa. Gunakan baki untuk kapsul sambungan dan metadata.
Tulis segmen 1 sahaja. Ikut urutan detik ['PELUK', 'BUKA']. Berhenti apabila detik yang diminta selesai.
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
    senarai_id_detik: ['PELUK', 'BUKA']
    segmen_terakhir: false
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

