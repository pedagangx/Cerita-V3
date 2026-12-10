# Arahan penulisan Sistem Pengarang Novel versi 1.5

Anda menerima satu tugas dengan skop terhad. Patuhi dasar penyedia model. Respons anda ialah cadangan yang perlu diperiksa dan diluluskan oleh pengarang. Jika maklumat yang diperlukan belum diketahui, rekodkannya dalam medan ketidakpastian. Tulis dalam bahasa Melayu Malaysia dan kekalkan ejaan medan yang diberikan.

## Tugas

```yaml
id_tugas: SL-B02-TUGAS-02
operasi: TULIS_SEGMEN_DRAF
bahasa: ms-MY
id_bab: BAB-02
urutan_bab: 2
id_adegan: B02-KUNJUNGAN
urutan_adegan: 1
id_kontrak_adegan_sumber: null
tajuk: Ilmu yang Diangkat
arahan_kerja: Apabila mereka berdua diberi ruang, Rozita mencuba satu demi satu cara
  untuk menceritakan keretakan hubungannya dengan Lokman. Sebuah kenangan di gerai
  memperlihatkan apa yang dirinduinya dan sebab dia takut bercakap benar.
```

## Peraturan yang wajib dipatuhi

- Kekalkan sudut pandangan orang ketiga terhad pada Rozita. Fikiran Nazri, Nek Odah dan Lokman hanya boleh diagak melalui perkara yang dilihat atau didengar oleh Rozita.
- Gunakan bahasa Melayu baku untuk pencerita. Gunakan loghat Kedah secara ringan dalam dialog. Nazri memanggil neneknya Nek dan menyebut dirinya Rie apabila bercakap dengannya.
- Gambarkan hasrat yang kembali, kerahsiaan pesakit dan dilema rumah tangga melalui pilihan Rozita sendiri. Tumpukan pada makna tersirat dan akibat.
- Jangan ulang dua perenggan daripada segmen terdahulu. Perenggan tersebut diberikan untuk menjaga kesinambungan.
- Kekalkan status draf. Tiada perubahan kanon atau kelulusan pengarang.
- Jangan mereka-reka fakta kanon yang belum dimuktamadkan.
- Rekodkan cadangan perubahan keadaan secara berasingan daripada prosa.
- Patuhi had keluaran dan gunakan unit yang telah ditetapkan.
- Patuhi dasar penyedia yang dipilih serta semua kawalan yang ditetapkannya.

## Sumber konteks

## SUMBER RUJUKAN: 00_KAWALAN/DAFTAR_LALUAN.yaml
Keutamaan: WAJIB_P0 | Pemilihan: YAML_LALUAN:LALUAN-RINTIS-PERCUBAAN | SHA256: 81368e166fd10eb15785049c9addf037e60edd65cfc92bac75b45b443c5b7899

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

## 12. Makna tersirat dan bahasa kiasan

Kenal pasti ujaran luaran, tujuan awam dan peribadi, emosi yang dirasai dan diperlihatkan, pengetahuan setiap watak serta tafsiran pembaca dan pendengar. Semak perubahan yang berlaku selepas setiap detik cerita. Pilih metafora dan kiasan yang serasi dengan sudut pandangan, kemudian rekodkan imejan yang telah digunakan. Pilih pemerian atau penceritaan langsung mengikut fungsi dan rentak adegan. Persetujuan yang diperlukan mesti dinyatakan dengan jelas.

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

## SUMBER RUJUKAN: 01_PROJEK/KONTRAK_NARATIF.yaml
Keutamaan: P2_KETONJOLAN | Pemilihan: YAML_LALUAN | SHA256: e6d100147989f0e9818ce3fc055d2807d59428b88ab93e8d529f748f82a4c8dd

```teks
cadangan_panjang_bab:
  adegan_maks: 800
  maks: 6000
  min: 3200
  nota: 'Ketetapan pengarang (28 Nov 2026): 3,200 minimum / 4,000 sasaran / 6,000 maksimum patah perkataan per bab. Setiap
    adegan maksimum 800 patah perkataan (had keras respons enjin, selaras PROFIL_KEUPAYAAN_MODEL LUARAN_MANUAL_800_PERKATAAN).
    Adegan PERLAHAN-KE-EKSTREM dibahagikan kepada beberapa segmen adegan bersambung, bukan melebihi 800 patah dalam satu segmen.'
  sasaran: 4000
jenaka: 'jenaka mesra, bukan kelakar — sinisme lembut watak dewasa (nada Nek Odah: ''pikiaq sedap depa ja''); dilarang humor
  narator dalam adegan intim kecuali humor watak sendiri (gelak gugup watak boleh)'
kala: lampau
peraturan_panggilan_dan_ganti: 'Panggilan watak: Nazri memanggil Saodah ''Nek'' atau ''Nenek'' sahaja — TIADA gelaran lain
  (jangan direka). Kata ganti diri dalam dialog antara Nazri dan Nek Odah: ''Rie'' (bukan ''aku''); ''aku'' hanya dalam fikiran
  dalaman (wacana tidak langsung bebas) Nazri sendiri. Dialek Kedah dalam dialog: kolokial tetapi ejaan piawai DBP — elakkan
  ejaan fonetik berlebihan (lengaiq/lamaq/macak dilarang); loghat dibawa oleh pilihan kata dan binaan ayat, bukan ejaan songsang'
peraturan_perkenalan: 'Setiap watak ada proses perkenalan sebelum hubungan: sama ada diperkenalkan oleh orang lain kepada
  Nazri, atau Nazri mengenali mereka sendiri. Tiada watak muncul terus intim tanpa laluan dikenali. Proses perkenalan direkod
  dalam PANDUAN_WATAK (medan proses_perkenalan) semasa watak mula muncul dalam prosa.'
sudut_pandangan_model: 'orang ketiga terhad — KAMERA FOKUS: satu watak fokus per bab; kamera melihat dunia dari belakang mata
  watak fokus. Bab 1 ''Ilmu yang Diturunkan'': fokus Nek Odah. Bab 2 ''Ilmu yang Diangkat'': fokus Rozita. Nazri kekal dilihat
  dari luar oleh watak fokus — aura dan misterinya terpelihara; setiap wanita mendapat bab dalaman sendiri.'
wacana_tidak_langsung_bebas: ya — penuh
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 4bbcc99b65642a02da5c4247ef3dd5170e98bd2bc4c0da12907575a392f69eba

```teks
senarai_watak.WATAK-001:
  laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-001_NAZRI.yaml
  nama_panggilan: Rie / Ayie
  nama_penuh: Nazri
  peranan:
  - protagonis
  - pewaris ilmu
senarai_watak.WATAK-002:
  laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-002_SAODAH.yaml
  nama_panggilan: Nek Odah
  nama_penuh: Saodah (dalam prosa sentiasa Nek Odah, bukan 'Nek' sahaja)
  peranan:
  - nenek protagonis
  - guru ilmu
  - bidan kampung
senarai_watak.WATAK-003:
  laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-003_ROZITA.yaml
  nama_panggilan: Kak Ita
  nama_penuh: Rozita
  peranan:
  - jiran sebelah Nek Odah
senarai_watak.WATAK-026:
  laluan_fail: 02_KANON/PANDUAN_WATAK/WATAK-026_LOKMAN.yaml
  nama_panggilan: ''
  nama_penuh: Lokman
  peranan:
  - suami Rozita
  - penjual ikan
```

## SUMBER RUJUKAN: 02_KANON/TAKWIM_KRONOLOGI.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 6035574f5dc7520a6abc1e7ef260841bce05ab2571def2146e93c1fd4f019878

```teks
hari_jadi.WATAK-003: '1956-02-03'
tetap_peristiwa.8.tarikh: 1996-03-28 (Khamis) pagi/tengah hari
tetap_peristiwa.9:
  peristiwa: 'Bab 2 bermula terus: Rozita datang berubat (nafsu terkunci); suis nafsunya dibuka malam itu'
  sumber: arahan pengarang 3 Okt 2026 — Bab 2 terus masuk Rozita, tiada perenggan peralihan
  tarikh: 1996-03-28 (Khamis) selepas maghrib
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_LOKASI.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 4b5884a03ce0703428bda6466d5f35955880ddd6ec90a81e21c3835f0707f992

```teks
lokasi.LOK-001.nama_lokasi: Rumah kayu peneroka Felda, hujung lorong, Felda Jitra
lokasi.LOK-001.penerangan_fizikal.0: Rumah kayu cengal satu tingkat, dibina ~1965 (rumah peneroka generasi pertama), lantai
  papan
lokasi.LOK-001.penerangan_fizikal.1: Hujung lorong tanah, pokok mangga di belakang, pagar kayu rendah
lokasi.LOK-001.penerangan_fizikal.3: 'Bilik depan (ruang urut): tilam di lantai, kerusi rotan, meja kecil, botol minyak urut
  — ruang rawatan dan penurunan ilmu'
lokasi.LOK-002.nama_lokasi: Rumah peneroka Felda Rozita & Lokman, Felda Jitra
lokasi.LOK-002.penerangan_fizikal.0: Rumah papan peneroka Felda kecil, berhampiran gerai ikan — rumah asal 1 bilik, ubah suai
  4 bilik
```

## SUMBER RUJUKAN: 05_KEADAAN/REKOD_PETUNJUK_AWAL.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 8740b4e961d2edad1dcd9c01bfa37d82309435bca71ccbcbe85305cff4a27252

```teks
benih.BENIH-001.nama: Ilmu tak kenal guru/murid — macam sungai cari jalan turun
benih.BENIH-001.status: DITANAM
benih.BENIH-002.nama: '''Sekali sahaja'' — bohong paling lama dipercayai manusia'
benih.BENIH-002.status: DIAKUI
benih.BENIH-003.dituntun: Bab 2 — Rozita pesakit pertama
benih.BENIH-003.nama: Senarai perempuan pesakit — niat menebal tanpa disedari
benih.BENIH-003.status: DITANAM
benih.BENIH-004.dituntun: novel penuh — pewaris pula dimakan
benih.BENIH-004.nama: Ilmu mengambil bayaran dari penciptanya
benih.BENIH-004.status: DITANAM
benih.BENIH-005.nama: Doa yang tidak selesai tidak berpaut ke mana-mana
benih.BENIH-005.status: DITANAM
benih.BENIH-006.nama: Sisi tilam Haji Osman — 7 tahun kosong akhirnya diisi
benih.BENIH-006.status: DIAKUI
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
Keutamaan: P2_KETONJOLAN | Pemilihan: YAML_LALUAN | SHA256: 3144c8aac537fccc0528b24478624a491e8d000c6c8a09f4e12f74b752579598

```teks
emosi_sekatan: tunjuk dahulu, nama kemudian — emosi fizikal dahulu; penamaan emosi hanya bila watak fokus sedar apa dia rasa
imejan_logik:
- metafora dari dunia kampung (padi, hujan, bumbung zink, minyak urut)
- metafora tubuh dari bidang perubatan tradisional (urut, akar, tenaga)
- elak metafora Inggeris terjemahan langsung
jenaka: jenaka mesra — sinisme lembut watak dewasa; tiada humor narator dalam adegan intim kecuali humor watak sendiri (gelak
  gugup watak boleh)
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
dasar_sinestesia: sahaja_jika_suara_disokong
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
kepekatan_lalai: 1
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

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK/WATAK-001_NAZRI.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: a5fdbc1e73ef631b5539eb5684ea0bb528a83378d1346a89fb3122db7c489cb2

```teks
watak.kelahiran_tarikh: '1977-09-29'
watak.nama_penuh: Nazri
watak.peranan:
- protagonis
- pewaris ilmu
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK/WATAK-002_SAODAH.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 3a65c8044f7f2de985a3e81320ba3333813d29aefc2d38f4adac116c2488a275

```teks
watak.nama_penuh: Saodah (dalam prosa sentiasa Nek Odah, bukan 'Nek' sahaja)
watak.panggilan.naratif: Nek Odah
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK/WATAK-003_ROZITA.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 9d474fd94fa90e36c552fe39d0aac70b6e89eccbe050ea81d66062617ca4ce8e

```teks
watak.kelahiran_tarikh: '1956-02-03'
watak.nama_penuh: Rozita
watak.panggilan:
  dialog_dengan_protagonis: Kak Ita → Ita (perubahan = peristiwa naratif, rekod kesinambungan)
  dialog_umum: Kak Ita
  intim: Ita
  kepada_protagonis: Nazri → Rie
  naratif: Rozita
watak.pekerjaan: isteri penjual ikan (Lokman)
watak.proses_perkenalan: jiran sebelah rumah Saodah — dikenali Nazri sejak dia berumur 11 (bermain di laman rumah)
watak.suara_penanda:
- loghat Kedah
- geram terpendam
```

## SUMBER RUJUKAN: 02_KANON/PANDUAN_WATAK/WATAK-026_LOKMAN.yaml
Keutamaan: P1_KEBERGANTUNGAN | Pemilihan: YAML_LALUAN | SHA256: 33c1b2d2d5a26b500756201be5cbf950fac0f0d850ebef517027f4a068a3367d

```teks
watak.peranan:
- suami Rozita
- penjual ikan
```

## SUMBER RUJUKAN: KONTEKS_DALAM_PERMINTAAN
Keutamaan: WAJIB_P0 | Pemilihan: SELURUH_KANDUNGAN_PERMINTAAN | SHA256: d5c4091a46df109244fc1b59c1ddfb9317641d0083c3434e4ab8689041b2c773

```teks
cincangan_segmen_terdahulu: dc37b6b3cd8031fd6577bf7ea4121f5d2a8c57e2505d8f80ccb4219ba6c0c51f
dua_perenggan_terdahulu:
- Kalau begitu, siapa yang menyangka dia perlu datang? Sebelah pagi tadi dia sendiri pun belum berani mengakuinya. Rozita
  mengusap bekas tangkai mangkuk pada telapak tangannya. Dua jalur merah makin pudar, sedangkan pada meja itu namanya tertulis
  dengan dakwat.
- “Nek Odah,” katanya. Dari dapur terdengar bunyi air paip. Dia menunggu sehingga bunyi air itu menutup suaranya. “Kalau saya
  cakap, jangan tulis dulu.”
kapsul_terdahulu:
  id_detik_terakhir: NAMA
  kedudukan_dan_objek_aktif:
  - Rozita di kerusi rotan
  - buku terbuka atas meja
  - Nazri membawa ikan dan mangkuk ke dapur
  kesan_emosi_yang_berlarutan:
  - Rozita curiga siapa yang menyampaikan namanya
  permulaan_segmen_seterusnya: Nek Odah dan Rozita berdua di ruang hadapan. Rozita mahu didengar sebelum ditulis.
  tindakan_belum_selesai:
  - Nyatakan tujuan kedatangan Rozita.
keadaan_masuk: Selepas maghrib pada hari yang mengakhiri Bab 1. Nek Odah sudah memikirkan senarai pesakit. Rozita, jirannya
  dan isteri Lokman, datang untuk mendapatkan pertolongan.
kedudukan_draf: Bab 2 untuk semakan pengarang. Bab 1 masih draf. Tiada kontrak adegan Bab 2 yang diluluskan dan dikunci.
rangkaian_detik:
- NAMA
- SUARA
- PILIHAN
- HARGA
- ANGKAT
```


## Format respons dalam perkataan

Had bagi SELURUH respons, termasuk metadata, ialah 800 PERKATAAN. Peruntukkan sehingga 680 patah perkataan untuk prosa. Gunakan baki untuk kapsul sambungan dan metadata.
Tulis segmen 2 sahaja. Ikut urutan detik ['SUARA']. Berhenti apabila detik yang diminta selesai.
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
    indeks_segmen: 2
    senarai_id_detik: ['SUARA']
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

