id_laporan: LAPORAN-VA003-WAKIL-RINGKASAN
tarikh: '2026-12-12'
pengganti_kepada: Venice (audit wakil, Seksyen 3 arahan VA003)
sha_mula: bd493bb
sha_akhir: (lihat komit laporan)
status: SELESAI_SEBAHAGIAN

# NOTA JUJUR
Audit wakil penuh bagi 33 dosier + 26 LOK belum selesai. Laporan ini meliputi lapan fail
kanun dalam skop 3.1 dan pengesahan ketujuh-tujuh konflik 3.3. Setiap petikan diambil daripada
fail pada sha_mula dan boleh disemak dengan `git show bd493bb:<laluan>`.

# JADUAL FAIL (format 3.2 a-e)
fail:
  - laluan: 02_KANON/PETA_HUBUNGAN_KELUARGA.yaml
    bait: 29251
    status: DILULUSKAN_DAN_DIKUNCI
    kuasa_rujukan: KANON
    rujukan_watak: 88
    rujukan_bab_atau_kod: 'tiada bab, tiada D0x, tiada R0x'
    medan_kosong: 0
    cadangan_rumah: 'kekal kanun; gabung ke KANUN_KELUARGA_DAN_NASAB (4.7) selepas audit penuh'
    contoh_petikan:
      - {baris: 14, petikan: '- WATAK-002'}
      - {baris: 15, petikan: '- WATAK-003'}
  - laluan: 02_KANON/PETA_PENEMPATAN_FELDA.yaml
    bait: 9101
    status: DILULUSKAN_DAN_DIKUNCI
    kuasa_rujukan: KANON
    rujukan_kod_rumah: 26
    rujukan_watak: 3
    medan_kosong: 8 (akses_khusus dan ciri_khusus bagi R024, R042, R132, R151)
    cadangan_rumah: 'kekal kanun. Kod R0xx DIBENARKAN kerana ia kod rumah berterusan, bukan generasi lama; kecualikan daripada larangan 2.3'
    contoh_petikan:
      - {baris: 323, petikan: "R151: pasangan ialah Najmuddin (WATAK-024, berkahwin dengan Wahida)"}
      - {baris: 343, petikan: 'berkuat kuasa selepas intim pertama (B3); sebelum itu malam Nazri di Nek Odah. Rujuk WATAK-001 jadual_malam'}
  - laluan: 02_KANON/PETA_NASAB.md
    bait: 3231
    rujukan_bab_atau_kod: 'tiada'
    cadangan_rumah: 'kekal; gabung ke KANUN_KELUARGA_DAN_NASAB (4.7)'
  - laluan: 02_KANON/ATURAN_HORMAT.yaml
    bait: 2079
    status: DRAF
    medan_kosong: 9 (dibenarkan/dilarang/wajib dalam 5 peraturan)
    cadangan_rumah: 'pindah ke KANUN_HUBUNGAN seksyen 4 (4.2)'
  - laluan: 02_KANON/ATURAN_PENUTUP_BAB.yaml
    bait: 718
    status: DRAF
    cadangan_rumah: 'pindah ke ATURAN_ADEGAN (4.3)'
  - laluan: 02_KANON/ATURAN_TAHAP_PANAS.yaml
    bait: '(lihat fail)'
    status: DRAF
    cadangan_rumah: 'pindah ke ATURAN_ADEGAN (4.3)'
  - laluan: 02_KANON/RENTETAN_KEJANGGALAN.yaml
    bait: 776
    rujukan_bab_atau_kod: 'tiada'
    cadangan_rumah: 'kekal kanun'
  - laluan: 02_KANON/SKEMA_LEJAR_FIZIKAL.yaml
    bait: 1418
    cadangan_rumah: 'kekal kanun (skema)'
  - laluan: 02_KANON/KANON_SIGNATURE_SEKS_WATAK.md
    bait: 14629
    rujukan_bab_atau_kod: 'BANYAK - diserahkan kepada 4.4a'
    cadangan_rumah: 'pindah per-watak ke dosier; arkib selepas itu'

# KONFLIK 3.3 — SEMUA DISAHKAN DI TEMPAT BERLAKU
konflik:
  - id: K1
    isu: Rozita 31 Mac lawan 28 Mac
    dapatan: 'PANDUAN_NOVEL menulis "dibuka malam 31 Mac 1996"; TAKWIM menulis 1996-03-28'
    tindakan: DIBETULKAN - PANDUAN_NOVEL kini 28 Mac
  - id: K2
    isu: Umur Nazri ketika pindah 1988, 11 lawan 10
    dapatan: 'PANDUAN_NOVEL "sejak Oktober 1988 (umur 11)"; lahir 1978-02-28 bermakna 10 tahun pada Okt 1988'
    tindakan: DIBETULKAN - kini umur 10
  - id: K3
    isu: Najmi lahir 1975-08-20 lawan 1975-06-30
    dapatan: 'dosier WATAK-025 kelahiran_tarikh 1975-06-30; nota_migrasi menulis 1975-08-20'
    tindakan: DIBETULKAN - nota_migrasi ikut dosier
  - id: K4
    isu: Bekal 14,000 / 3,000 lawan 9,300 / 1,500
    dapatan: 'KANON_SIGNATURE "RM3,000" bagi Rohani dan Nek Odah; A23 muktamad 9,300 dengan Rohani 1,500'
    tindakan: DISAHKAN; pemindahan ke dosier dalam 4.4d
  - id: K5
    isu: Tiket wayang RM2.50 lawan RM6-7
    dapatan: 'LOK-023 "tiket RM2.50" dua kali; PANDUAN_EKONOMI RM6-7'
    tindakan: DIBANGKITKAN sebagai kotak keputusan (belum dipilih)
  - id: K6
    isu: Habibah "penghuni R042", kod R lapuk
    dapatan: 'PANDUAN_WATAK "penghuni R042 (Blok 1/Lorong 1)"; peta penempatan R042 id_lokasi LOK-003'
    tindakan: 'tiada percanggahan sebenar - R042 masih kod sah; yang lapuk ialah pemakaiannya dalam induk selepas induk dijadikan cermin (4.11)'
  - id: K7
    isu: Sempadan FASA-1
    dapatan: 'PETA_FASA_LOKASI "Mei 1996 - Ogos 1996"; tetapi prolog dibuka 28 April'
    tindakan: 'DIBANGKITKAN kepada pengarang; nota_sempadan ditambah menjelaskan tarikh ialah permulaan penekanan, bukan permulaan cerita'

# FAKTA LAPUK LAIN YANG DIBETULKAN (4.12/4.6)
lain:
  - 'PANDUAN_DUNIA_CERITA tarikh_mula "Mei 1997" -> 1996-04-28'
  - 'PANDUAN_DUNIA_CERITA "London, Bersatu kerajaan" -> "London, United Kingdom"'
  - 'TAKWIM: label "PENUTUP Bab 1" dan "Bab 2 bermula" diganti anchor peristiwa'
  - 'PETA_FASA_LOKASI: "Bab 1 dan Bab 2" -> "bab pembuka yang sudah ditulis"'
  - 'PANDUAN_EKONOMI: nota_harga_1996 "Bab 1" -> "bab pembuka"'

# UJIAN BAHARU — BUKTI GAGAL-DAHULU
ujian:
  - id: uji_satu_rumah
    gagal_dahulu: '3 fail gagal (PANDUAN_EKONOMI, PETA_FASA_LOKASI, TAKWIM)'
    selepas: '24 fail diuji, 0 gagal'
  - id: uji_status_berfasa
    gagal_dahulu: 'versi pertama 23 gagal; diperhalusi kepada 5 gagal sebenar'
    selepas: '41 dosier, 0 gagal, 17 amaran (status stabil atau perlu pengarang sahkan)'
    nota: 'versi pertama terlalu kasar - menghukum watak yang sudah mati sebelum cerita (Haji Nordin). Diperhalusi dengan penanda perubahan.'

# BELUM SELESAI
belum:
  - '33 dosier dan 26 LOK dalam skop 3.1 belum dibaca penuh'
  - 'cadangan rumah_fakta per fakta belum disenaraikan (format 3.2e) untuk dosier/LOK'
  - 'DAFTAR_OBJEK, LEJAR_BUKTI, induk cermin, semua gabungan 4.x'

batas: 'Rujukan WATAK-0xx belum disemak satu-satu terhadap dosier (format 3.2c) kecuali yang tersentuh konflik.'
