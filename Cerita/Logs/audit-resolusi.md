<!-- SEJARAH — naskhah lama. Bukan rekod aktif sejak reset 2026-12-11 (DISEMBER-PEMBERSIHAN-116). Rujuk 05_KEADAAN dan 09_REKOD untuk rekod aktif. -->
---
name: audit-resolusi
description: Audit resolusi Segitiga Larangan — 56 isu dilaksanakan.
---

# Audit Resolusi — Segitiga Larangan

**Dicipta:** 2026-08-29
**Status:** ✅ SELESAI (commit `ac23d64`) — semua 56 isu dilaksanakan
**Jumlah isu:** 56 (10 ketidakkonsistenan + 8 lokasi + 15 watak/dinamik + 11 sistem/bible + 6 deria + 6 katalog akta)

---

## G. ITEM TAMBAHAN (DITANGGUH DARI AUDIT AWAL)

### G1. Tiada rujukan pakaian, aksesori & possesi

**Pilihan (PENGGUNA):** Tambah rujukan baharu — pakaian (termasuk pakaian dalam), aksesori pada tubuh, possesi/asset.

**Status:** ✅ SELESAI — `09_rujukan/panduan-pakaian.md` dicipta (commit `ac23d64`).

**Kandungan:**
- Prinsip asas (pakaian ubah tubuh, tanda status, koreografi intim, bukti, berubah mengikut masa)
- Katalog pakaian per-watak (12+ watak, kampung + London)
- Aksesori per-watak (subang, gelang, jam, cincin)
- Possesi/asset per-watak (kereta, syarikat Natalie, kontras Dato' Razali)
- Kesan pakaian pada kedudukan tubuh (push-up bra, heels, ketat/longgar, tudung)
- Pakaian dalam adegan intim (urutan menanggalkan per-watak, kain & bunyi, pakaian yang tinggal)
- Pakaian sebagai bukti (harem)
- Pakaian sebagai status (kontras ekonomi D1)
- Senarai semak penulisan

---

## A. KETIDAKKONSISTENAN ANTARA FAIL (10 isu)

### A1. Rozita: "Berkahwin dengan Lokman" vs "Janda"

**Pilihan (PENGGUNA):** Rozita **masih berkahwin dengan Lokman** (penjual ikan). Lokman masih suami Rozita. `watak.md` betul. Dinamik perlu dikemas kini.

**Penerangan:** Rozita berkahwin dengan Lokman, suami masih ada. BREK utama = suami balik (risiko tertinggi), bukan jiran. Ini berbeza dari cadangan awal (janda). Dinamik kampung perlu dikemas kini: buang "Janda", tukar ke "Berkahwin, suami menjauh".

**Contoh:**
- `dinamik_keluarga_kampung.md`: "Janda" → "Berkahwin dengan Lokman (penjual ikan). Suami menjauh sejak bersalin, tetapi masih suami"
- BREK Rozita: suami balik = risiko tertinggi, bukan tiada suami

---

### A2. Umur Halimah: 43 vs 48→52

**Pilihan:** Halimah **48→52** (bible-pulang.md betul). Fail sistem perlu dikemas kini ke 48-52.

**Penerangan:** Garis masa menetapkan Halimah berkahwin Megat ~1980an, Nazri dilahirkan ketika Halimah ~30. Jika Nazri 18 di Prolog I, Halimah mesti ~48. Umur 43 tidak konsisten dengan garis masa. Sistem fisiologi/bahasa tubuh ditulis awal, sebelum bible-pulang menetapkan umur rasmi.

**Contoh:**
- `sistem-bahasa-tubuh.md`: "Halimah (43)" → "Halimah (48-52)"
- `sistem-jagaan-selepas.md`: "Halimah (43)" → "Halimah (48-52)"

---

### A3. Umur Nazri: 18→22 vs 25

**Pilihan:** Nazri **18→22** (bible-pulang.md betul). Fail sistem perlu dikemas kini ke 18-22.

**Penerangan:** Premis dan garis masa jelas: Nazri 18 di Prolog I, 22 di Bab 01 (4 tahun London). Umur 25 dalam fail sistem ialah ralat dari draf awal.

**Contoh:**
- `sistem-bahasa-tubuh.md`: "Nazri (25)" → "Nazri (18-22)"
- `sistem-jagaan-selepas.md`: "Nazri (25)" → "Nazri (18-22)"

---

### A4. Nama Angela: "Whitmore" vs "Okonkwo"

**Pilihan:** **Angela Okonkwo** (Status Terkini betul). Okonkwo ialah nama keluarga Nigeria (Igbo) — konsisten dengan latar belakang Afrika.

**Penerangan:** Angela ialah watak Afrika (Nigeria). Okonkwo ialah nama Igbo yang sahih. Whitmore kedengar Inggeris — tidak konsisten dengan bangsa.

**Contoh:**
- `keadaan-watak.md`: "Angela Whitmore" → "Angela Okonkwo"

---

### A5. Umur Natalie: 20 vs 21

**Pilihan (PENGGUNA):** Natalie **statik 23**. Ketika Nazri umur 19, Natalie merupakan pelajar tahun tiga, sama tua setahun seperti Marcus.

**Penerangan:** Natalie lebih tua dari Nazri ~4 tahun. Pelajar tahun tura ketika Nazri mula pengajian. Marcus juga ~22-23.

**Contoh:**
- `Status Terkini.md`: "statik: 21" → "statik: 23"
- `keadaan-watak.md`: "statik: 20" → "statik: 23"

---

### A6. Umur Yuki: 18→21 vs 18→22

**Pilihan (PENGGUNA):** Yuki **statik 19**. Rakan sekuliah Nazri, muncul selepas Nazri mula pengajian/bertanding jawatan presiden.

**Penerangan:** Yuki bukan 18 di baseline — dia 19 ketika muncul (selepas Nazri mula uni, ~Intermission 05). Jika statik 19 dan 4 tahun lalu, dia 23 di Bab 01.

**Contoh:**
- `Status Terkini.md`: "statik: 18" → "statik: 19"
- `keadaan-watak.md`: "statik: 18" → "statik: 19"
- Teks Intermission 15: betulkan umur Yuki mengikut garis masa (19 + tahun berlalu)

---

### A7. Wahida: "Berkahwin" vs "Dijodohkan"

**Pilihan (PENGGUNA):** Wahida **berkahwin dengan Najmi pada tahun kedua pengajian Nazri** di London. Selepas setahun kahwin, Najmi lumpuh (~6 bulan selepas kahwin). Selepas tahun ketiga pengajian, Nazri pulang ke Jitra — bermakna Wahida telah berkahwin setahun, Najmi lumpuh ~6 bulan.

**Penerangan:** Wahida TIDAK berkahwin sebelum Prolog I. Perkahwinan berlaku semasa Nazri di London (tahun kedua pengajian). Najmi lumpuh 6 bulan selepas kahwin. `watak.md` perlu dikemas kini — bukan "berkahwin" di Prolog I, tetapi kahwin semasa Intermission.

**Contoh:**
- `watak.md` §8: "Berkahwin dengan Najmi" → "Dijodohkan/dikahwinkan dengan Najmi pada tahun kedua pengajian Nazri di London. Najmi lumpuh ~6 bulan selepas kahwin"
- `dinamik_keluarga_kampung.md`: Kemas kini timeline — kahwin di Intermission ~06-07, Najmi lumpuh ~Intermission 09-10
- BREK Wahida: suami lumpuh (tidak boleh ganggu secara fizikal, tetapi sedar? mungkin sedar)

---

### A8. Header §13 Angela concatenated

**Pilihan:** Betulkan formatting — tambah `---` dan line break sebelum `## 13.`

**Contoh:** Baris 602: `...Westminster)## 13. Dr. Angela` → tambah `---` dan newline sebelum `## 13.`

---

### A9. Faridah: "belum dinamakan" vs fully described

**Pilihan:** Kemas kini `watak.md` §5 untuk merujuk Faridah.

**Contoh:**
- `watak.md` §5: "isteri muda Megat belum dinamakan" → "isteri muda Megat ialah Faridah (rujuk watak_sampingan.md §C)"

---

### A10. Cowgirl Rozita: "Mimpi sahaja" vs contoh non-mimpi

**Pilihan:** Status betul ialah **"Mimpi sahaja"**. Contoh ayat perlu ditandai sebagai mimpi.

**Contoh:**
- `katalog-akta-seks.md` Cowgirl contoh: tambah prefiks "(Mimpi Nazri — bukan adegan sebenar)"

---

## B. GAP LOKASI (8 isu)

### B1. 4 lokasi dirujuk tetapi tiada entri

**Pilihan:** Cipta 4 entri baharu: `#belakanghalimah`, `#biliknatalie`, `#perpustakaanuni`, `#rumahkeluargakl`.

**#belakanghalimah** — Ruang luar belakang rumah Halimah: pokok rambutan, pagar, kawasan sunyi. Risiko SANGAT TINGGI (luar, terbuka, jiran nampak). Bau rambutan masak, bunyi cicak, daun kering. Fungsi: adegan seks luar, thrill tinggi.

**#biliknatalie** — Bilik Natalie di asrama UK: bilik kecil, katil bujang, meja, rak buku. Risiko SEDERHANA (asrama, jiran bilik sebelah). Bau perempuan muda, poster, lampu malam. Fungsi: Natalie hilang dara (I13-14).

**#perpustakaanuni** — Perpustakaan King's College: ruang awam akademik, rak buku, sudut sunyi. Risiko SANGAT TINGGI (awam, CCTV). Bau buku lama, senyap, lampu neon. Fungsi: adegan seks semi-awam (Angela, Natalie).

**#rumahkeluargakl** — Rumah Dato' Razali, Klang Valley: rumah besar mewah, taman. Risiko TINGGI (keluarga, kakitangan). Bau rumah mewah, hawa dingin, perabot mahal. Fungsi: Amirah, Datin Mariana, konflik Dato' Razali vs Nazri.

---

### B2. Estet keluarga Sophia tiada entri

**Pilihan:** Cipta entri **#estetclarke** — estet luar bandar England, rumah besar keluarga Clarke, taman luas. Bau kayu oak, taman, hujan. Fungsi: Sophia di estet (I14), Nazri kunjung, perpisahan, anak.

---

### B3. PERUBAHAN LOKASI [DINAMIK]: 0/13 entri

**Pilihan:** Tambah seksyen PERUBAHAN [DINAMIK] ke semua 13 entri.

**Contoh (Rumah Halimah):**
- Fasa 1 (Prolog I-III): Rumah keluarga — Halimah, Megat (jarang), Nazri, Naimah & Salim
- Fasa 2 (Prolog IV-V): Megat pindah ke Faridah. Halimah + Nazri. Naimah pindah ke rumah sendiri
- Fasa 3 (Intermission 01-15): Nazri di London. Halimah seorang. Bilik Nazri kosong
- Fasa 4 (Bab 01+): Nazri pulang. Bilik didiami semula. Atmosfera berubah

---

### B4. CATATAN PENULISAN: 0/13 entri

**Pilihan:** Tambah 2-3 baris Do/Don't/Inspirasi ke setiap entri.

**Contoh (Rumah Nek Odah):** Do: Bau ubat tradisional sebagai anchor. Don't: Jangan jadikan terlalu moden. Inspirasi: Rumah Tok Bidan Kuala Selangur.

---

### B5. Ciri Unik & Peralatan: 0/13 entri

**Pilihan:** Tambah 1-2 baris ke setiap entri.

**Contoh (Rumah Nek Odah):** Ciri Unik: Tingkap bilik ubat menghadap pokok bunga raya. Peralatan: Meja urut kayu, rak botol ubat, kain batik, cermin bulat.

---

### B6. Gustatory (Rasa): 0/13 entri

**Pilihan:** Tambah seksyen Gustatory ke entri dengan dapur/makanan.

**Contoh (Rumah Halimah):** Asam pedas, kari, ikan kering di udara. Air paip besi. Kopi kampung pahit+gula merah. Kuih lapis, kuih talam — santan dan gula.

---

### B7. Adegan Dirancang: 0/13 entri

**Pilihan:** Ekstrak dari "Kepentingan Naratif" jadi senarai berstruktur bernombor.

**Penerangan:** Template `lokasi.md` ada seksyen berasingan "Adegan yang Dirancang" sebagai senarai bernombor. Tetapi dalam 13 entri sebenar, maklumat ini dicampur ke dalam "Kepentingan Naratif". B7 cadang ekstrak jadi senarai berasingan untuk rujukan pantas. Ia cuma formatting, bukan content baharu.

**Contoh (Rumah Halimah):**
```
**Adegan Dirancang:**
1. Nazri balik dari London — bilik lama, ibu menunggu (Bab 01)
2. Halimah hantar Nazri "ajar" Faridah (Bab 01+)
3. Adegan intim Halimah-Nazri (Bab 01+, dirancang)
```

**Status (PENGGUNA):** Setuju selepas penjelasan

---

### B8. Kenangan Watak: tertinggal 5 entri pertama

**Pilihan:** Tambah ke Nek Odah, Rozita, Habibah, Pasar, Masjid.

**Contoh (Pasar Pagi):** Nazri: Pasar = ikut Nek Odah beli herba. Nek Odah: Pasar = cari bahan ubat, dengar gosip. Rozita: Pasar = jual kuih, jumpa Nazri (Prolog II).

---

## C. GAP WATAK & DINAMIK (15 isu)

### C1. Arc Spine: hanya 3/21+ unit

**Pilihan:** Kembangkan ke semua unit menggunakan garis_masa.md + seed-tracker.

**Contoh (Intermission 01):** Nazri: Tiba London, terkejut budaya | Maggie: Teman sewa, curiga | Sophia: Belum muncul

---

### C2. Seed Tracker: berhenti di S30 (Intermission 02)

**Pilihan:** Tambah S31-S60+ untuk Intermission 03-15 dan Bab 01+. Setiap unit ~2-3 benih.

**Contoh:** S31: Maggie mula ajar saham (I03) | S32: Sophia mula rapat (I03) | S33: Nazri berjaya saham (I03)

---

### C3. Skor Penerimaan: 0 untuk watak UK & Bab 01+

**Pilihan:** Kira skor awal berdasarkan Formula Penerimaan. Watak belum muncul = skor benih (0-5).

**Contoh (Maggie):** GAS: 5 (curiga) + BREK: 10 (risiko sosial) + SES/SIS: 20 (open-minded) + Tabu: 5 (low) = ~15 (Benih). Sasaran: 50-70.

---

### C4. Log perubahan hubungan: berhenti di Prolog III

**Pilihan:** Tambah log untuk Intermission 01-15 dan Bab 01+.

**Contoh:** I01: Maggie Kenalan→Teman sewa (+5) | I03: Maggie Teman→Rapat (+10) | I05: Maggie Rapat→Intim (+15)

---

### C5. Halimah tiada jenis klimaks

**Pilihan:** Halimah = **Perlahan-Menghadap (Slow Build)**.

**Penerangan:** Halimah ialah ibu — tabu tertinggi. Klimaks bukan ledakan, bukan ombak. Ia perlahan, berlapis, seperti bendungan yang pecah selepas lama tertahan. Konsisten dengan 7-stage escalation di bible-pulang.

**Contoh:**
- Fasa 1: Pernafasan dalam, mata terpejam — menahan
- Fasa 2: Badan menggeletar halus — bendungan mula retak
- Fasa 3: Suara kecil, bergetar — "Nazri..." — nama anak
- Fasa 4: Air mata + klimaks — pembebasan, bukan ledakan
- Fasa lembap: Tangis, pelukan, rasa bersalah + lega bercampur

---

### C6. Halimah bau terangsang & selepas

**Pilihan:** Defin bau terangsang dan selepas Halimah.

**Contoh:**
- Bau Terangsang: Melur + peluh ibu + air mani lama (Megat) — bau dahaga yang lama tertahan
- Bau Selepas: Pandan + peluh + air mani Nazri + air mata — bau pembebasan dan dosa bercampur

---

### C7. Watak UK tiada profil deria bau

**Pilihan:** Tambah signature bau untuk semua watak UK.

**Contoh:**
- Maggie: Lavender + vanilla + kopi — urban matang
- Sophia: Rose + kayu oak + teh Earl Grey — estet Inggeris
- Amirah: Melur + minyak zaitun + buku lama — pelajar Melayu London
- Angela: Shea butter + kacang tanah + kain Ankara — Afrika
- Yuki: Teh hijau + beras + kertas washi — Jepun minimalis
- Roslina: Kenanga + batu kapur + kain batik Kelantan — Melayu utara
- Claris: Peppermint + kertas fotostat + ubat batuk — pelajar kurang sihat
- Natalie: Perfume murah + rokok + kopi sejuk — mahasiswa terdesak

---

### C8. Watak UK tiada profil fisiologi

**Pilihan:** Tambah katalog respons fisiologi untuk watak UK utama.

**Contoh (Maggie):** Desire: Mata melebar, bibir terbuka, tangan ke leher. Climax: Badan kaku, tangan cengkam tilam, suara tertahan. After: Senyum, tangan di dada Nazri — tenang.

---

### C9. Watak UK tiada profil suara dialog

**Pilihan (PENGGUNA):** Tambah panduan suara dialog untuk watak UK. Khusus:
- **Maggie**: Kaji panduan suara wanita eksekutif elegan — confident, terkawal, berwibawa
- **Sophia**: Kaji suara anak duke + lesbian — posh, puitis, lembut, dengan subtext queer
- **Amirah**: Jadikan dia manja — spoiled, lembut, mengada-ngada, manis

**Penerangan:** Setiap watak UK perlu suara yang berbeza dan sahih. Maggie bukan sekadar "English RP" — dia wanita eksekutif yang elegan. Sophia bukan sekadar "posh" — dia anak duke dengan subtext lesbian. Amirah bukan sekadar "code-switch" — dia manja, mengada-ngada, manis.

**Contoh:**
- Maggie: "Darling, you can't possibly mean that" — elegan, terkawal, sedikit condescending
- Sophia: "I thought... perhaps... if you wanted to stay" — puitis, berhati-hati, subtext
- Amirah: "Nazri! Tak nak la! I said I want the one with strawberries!" — manja, campur English+Malay, mengada

---

### C10. Watak UK tiada jenis klimaks

**Pilihan (PENGGUNA):** Setuju. Buat rujuk silang dengan maklumat watak.md untuk tentukan jenis klimaks yang sesuai.

**Rujuk silang dengan `watak.md` personaliti:**

| Watak | Personaliti (watak.md) | Klimaks cadangan | Sebab |
|-------|----------------------|------------------|-------|
| Maggie | "Senyuman terlatih, mata membaca orang, dahaga tersembunyi di sebalik adab" | **Ledakan** — confident, tahu apa dia mahu, kawalan pecah mendadak |
| Sophia | "Lebih lembut dari Maggie, suka novelty, takut identiti retak" | **Ombak** — berlapis, lembut, puitis, identiti retak perlahan |
| Amirah | "Cantik, sedikit bangga, soft bila terbuka, dahaga validation" | **Tahan-Berhenti** — manja, menahan, malu, baru — klimaks tertahan lama |
| Angela | "Tajam, dominan, sukar percaya, mata tajam, suara dalam" | **Bertalu** — matang, berpengalaman, intens, bertubi-tubi |
| Yuki | "Senyap, observatif, blush mudah" | **Senyap** — minimalis, tenang, dalam, senyap |
| Roslina | "Tegas rasmi, lembut Kelantan bila pecah" | **Perlahan-Menghadap** — tegas di luar, pecah perlahan dari loghat Kelantan |
| Claris | "Tajam, status-conscious, benci Nazri pada awal" | **Ledakan** — muda, intens, tidak terkawal bila akhirnya pecah |
| Natalie | "Pendiam, pemerhati, sabar. Dingin, kalkulator. Wait and strike" | **Perlahan-Menghadap** — dingin, kalkulator, bila pecah dia pecah perlahan dan terkawal |

---

### C11. Natalie & Marcus tiada fail dinamik

**Pilihan:** Cipta `dinamik_natalie.md` dan `dinamik_marcus.md`.

**Contoh (dinamik_natalie.md):** I01-04: Mahasiswa biasa, tertarik Nazri | I05-08: Rapat, ada agenda | I09-12: Eskalasi | I13-14: Hilang dara | I13-15: Antagonis tersembunyi | Bab 01+: Antagonis di Malaysia

---

### C12. Kampung watak tiada dalam Status Hubungan Nazri

**Pilihan:** Tambah Rozita, Habibah, Naimah, Suraya, Wahida ke table.

**Contoh:** Rozita: Jiran, Prolog II intim, tiada kontak (London) | Habibah: Jiran, Prolog III intim, tiada kontak | Naimah: Kakak, Prolog IV benih, tiada kontak

---

### C13. Nek Odah: tiada tracking hubungan seksual

**Pilihan:** Tambah tracking Prolog I-V ke `dinamik_keluarga_kampung.md`.

**Contoh:** Prolog I: Nek Odah ajar Nazri (latihan, bukan penetrasi) | Prolog II-III: Latihan berterusan, eskalasi | Prolog IV-V: Hubungan berubah, Nek Odah mula terlibat emosi | I14: Meninggal

---

### C14. Suami Roslina: belum dinamakan

**Pilihan (PENGGUNA):** Namakan **Dr. Hafiz Hashim** — pensyarah di Universiti Malaysia, suami jarak jauh Roslina.

---

### C15. Nama anak Maggie & Sophia

**Pilihan (PENGGUNA):**
- Anak lelaki Maggie + Nazri: **Nathan Naz Clarke**
- Anak perempuan Sophia + Nazri: **Emily Sofrie Clarke**

---

## D. GAP SISTEM & BIBLE (11 isu)

### D1. Tiada konteks ekonomi

**Pilihan (PENGGUNA):** Setuju dimasukkan. Kembangkan konteks ekonomi dalam dinamik untung rugi dan cerita.

**Penerangan:** Konteks ekonomi bukan sekadar latar — ia plot driver. Berikut cadangan bagaimana ia berkembang:

**Dinamik Untung Rugi dalam Cerita:**

**1. Felda Jitra — Ekonomi Asas:**
- Peneroka Felda: getah/sawit, pendapatan sederhana, bergantung harga komoditi
- Megat: kerja kerajaan (pendapatan tetap, sederhana)
- Halimah: tiada pendapatan sendiri, bergantung Megat (yang dah pergi)
- Nek Odah: bidan kampung (pendapatan kecil, dalam bentuk barang/hati)
- Rozita: Lokman penjual ikan (pendapatan tidak tetap, miskin)
- Habibah: janda, ekonomi terdesak
- **Kontras**: Kehidupan kampung yang bergantung pada musim dan harga — getah/sawit naik turun. Nazri berasal dari sini.

**2. Nazri — Kekayaan Tersembunyi:**
- Maggie ajar Nazri jual beli saham di London (Intermission 03+)
- Nazri sangat pandai — ada bakat semula jadi untuk pasaran
- Mula dengan modal kecil, berkembang pesat
- Pendapatan: saham + pelaburan, tiada kerja formal
- **Kekayaan tersembunyi**: Nazri kaya tetapi tidak ketara. Tidak ada kereta mahal, tidak pamer. Duit di saham, bukan di tangan.
- **Ironi utama**: Dato' Razali pandang rendah Nazri sebab "tiada kerja tetap, tiada masa depan" — tetapi Nazri sebenarnya lebih kaya dari Dato' Razali

**3. Syarikat Keluarga Natalie — Plot Ekonomi:**
- Keluarga Natalie (Tan Sri Goh) ada syarikat **import-export elektronik** di Klang Valley
- Syarikat sederhana-besar, bukan konglomerat. Ayah Natalie pengasas, dah tua
- Natalie anak tunggal — rasa syarikat patut dia warisi
- **Nazri beli saham secara senyap** (Intermission 10-14) — melalui pasaran, quietly, guna duit saham
- Bila Nazri pulang ke Malaysia (Bab 01+), dia muncul sebagai **pemilik majoriti**
- Natalie terkejut — lelaki yang dia tidur dengan di London kini pegang syarikat keluarganya

**4. Dinamik Untung Rugi:**

| Watak | Untung | Rugi |
|-------|--------|------|
| Nazri | Syarikat Natalie, kekayaan saham, status ekonomi baru | Risiko: musuh baru (Natalie), perhatian tidak diingini |
| Natalie | — (rugi) | Syarikat keluarga, maruah, kawalan, rasa dikhianati (seks + ekonomi) |
| Dato' Razali | (berubah) — mula hormat Nazri bila tahu dia kaya | Status sosialnya tercabar — Nazri lebih kaya dari dia |
| Halimah | Anak kaya (tetapi tidak tahu) | Tetap miskin, tetap tunggu Megat |
| Maggie | Pelaburan Nazri berkata (dia ajar) | Nazri pulang, dia kehilangan akses |

**5. Bagaimana Ini Memacu Plot:**
- **Natalie sebagai antagonis ekonomi**: Bukan sekadar dendam peribadi — dia ada motif ekonomi. Nazri ambil syarikat, dia nak balik. Dia guna segala cara — sabotaj, fitnah, guna hubungan.
- **Dato' Razali berubah**: Bila tahu Nazri kaya, dia mula berbeza. Mungkin terima Nazri untuk Amirah? Atau sebaliknya — rasa terancam, lebih benci?
- **Halimah tidak tahu**: Nazri kaya tetapi ibunya masih miskin. Ironi — Nazri boleh bawa ibunya keluar dari Felda, tetapi Halimah tidak tahu. Ini paralel dengan "Nazri tidak tahu dia ada ibu yang dahaga" — dia juga tidak tahu dia ada kuasa ekonomi untuk ubah hidup ibu.
- **Maggie sebagai mentor ekonomi**: Maggie ajar Nazri, tetapi kini Nazri lebih besar dari Maggie. Dinamik kuasa berubah — pelajar lepas guru.

**6. Kesimpulan Ekonomi sebagai Tema:**
- Kekayaan tersembunyi vs kemiskinan terbuka
- Kuasa ekonomi vs kuasa sosial (Dato' Razali ada status, Nazri ada duit)
- Seks sebagai modal (Natalie tidur dengan Nazri, kemudian Nazri ambil syarikat — seks bukan sekadar seks, ia ekonomi)
- Kampung vs bandar: Halimah di Felda (miskin), Natalie di Klang Valley (kaya), Nazri di tengah-tengah

---

### D2. Tiada tempoh masa ditetapkan

**Pilihan (PENGGUNA):** **2016-2020** (pre-pandemic, bersih).

**Penerangan:** Nazri 18 di Prolog I (2016), 22 di Bab 01 (2020). Pre-Brexit referendum (Jun 2016), post-referendum tension. Tiada pandemi. Telefon pintar, WhatsApp ada tetapi tidak fokus. London post-Brexit transition sebagai latar, bukan plot.

---

### D3. Tiada kalendar musim

**Pilihan (PENGGUNA):** Setuju dengan cadangan Letta. Tambah kalendar musim ke `premis-struktur.md`.

**Jitra:**
- Prolog I (Mac-Mei 2016): Panas, kering — musim buah, bunga raya mekar
- Prolog II (Jun-Julai 2016): Hujan petang — musim rambutan
- Prolog III (Okt-Nov 2016): Monsun bermula — hujan lebat, bilik air zink berbunyi
- Prolog IV-V (Dis-Jan 2016-17): Monsun puncak — sejuk, gelap awal, rumah sempit

**London:**
- Intermission 01 (Sep 2016): Autumn — daun gugur, sejuk mula
- Intermission 05-08 (Jan-Apr 2017): Winter → Spring — gelap, sejuk
- Intermission 09-14 (Jun-Okt 2018-19): Summer → Autumn — panas, cerah
- Intermission 15 (Jan 2020): Winter — gelap, sejuk. Nazri bersedia pulang

---

### D4. Tiada pokok keluarga / peta hubungan

**Pilihan:** Tambah pokok keluarga text-based ke `keadaan-watak.md`.

**Contoh:**
```
Nek Odah (68) — bidan kampung
├── Halimah (48) — berkahwin Megat (50, berpisah)
│   ├── Nazri (18-22) — protagonis
│   ├── Najmudin (26) — askar
│   └── Najmi (28) — lumpuh, berkahwin Wahida (28)
├── Naimah (28) — berkahwin Salim
│   └── Salina (14) — anak tiri Salim
└── (adik-beradik lain — perlu sahakan)
```

---

### D5. Sistem harem terlalu ringkas (145 baris)

**Pilihan:** Kembangkan `sistem-harem.md` — tambah harem UK, konflik antara-arc, dimensi deria, ekonomi harem, timeline penemuan.

**Penerangan:** 16+ wan across dua benua tetapi fail paling pendek. Perlu: harem UK (Maggie, Sophia, Angela, Yuki, Claris, Natalie, Roslina), hierarki UK berbeza dari kampung, konflik antara kampung-UK bila wujud satu sama lain ditemui.

---

### D6. Tiada rujukan fiqh Islam

**Pilihan:** Tambah nota ringkas (3-4 baris) ke `sistem-hierarki-tabu.md` — istilah asas sebagai rujukan pantas penulis, bukan seksyen penuh.

**Penerangan:** Watak sudah tahu apa haram. Berat dosa datang dari hati, bukan dari teks undang-undang. Cukup untuk konsistensi istilah, tidak lebih.

**Contoh:**
```
Nota Istilah (Rujukan Pantas):
- Zina: Seks luar nikah — dosa besar
- Mahram: Hubungan haram kahwin (ibu, anak, saudara) — haram mutlak
- Mandi wajib: Wajib selepas seks — ritual penyucian
```

---

### D7. Tiada konteks masjid/komuniti Islam UK

**Pilihan (PENGGUNA):** Setuju. Buat carian lengkap untuk padanan lokasi yang sesuai di London — masjid, halal food, komuniti Melayu.

**Status: PERLU KAJIAN** — carian lokasi sebenar di London yang sesuai untuk cerita

---

### D8. Tiada panduan kumpulan/threesome

**Pilihan:** Tambah seksyen "Adegan Kumpulan" ke `panduan-kemahiran.md` dan `sistem-adegan-seks.md`.

**Penerangan:** Harem sebut "kongsi" tetapi tiada panduan craft. Threesome ada dalam katalog akta seks tetapi tiada panduan penulisan.

**Contoh:**
```
Panduan Adegan Kumpulan:
- Dinamik kuasa: Siapa pimpin? Siapa ikut?
- Sensori: Berbau berlapis — dua wanita, dua bau, bercampur
- Kamera: POV Nazri — tumpuan berpindah antara dua wanita
- Risiko: BREK berlipat — dua orang tahu, dua orang boleh dedah
- Aftercare: Lebih kompleks — dua orang perlu aftercare
```

---

### D9. Tiada panduan transaksi seks

**Pilihan:** Tambah seksyen "Transaksi Seks" ke `panduan-kemahiran.md`.

**Penerangan:** Angela (markah untuk seks) dan Roslina (suis) ada dinamik transaksi — seks sebagai pertukaran, bukan kasih. Ini berbeza dari tabu ibu/kakak dan perlu panduan craft berbeza.

**Contoh:**
```
Panduan Transaksi Seks:
- Dinamik kuasa: Siapa beri? Siapa terima? Siapa tentukan harga?
- Sensori: Lebih klinikal, kurang emosi — kecuali bila sempadan mula kabur
- Suara: Lebih formal, lebih terkawal — kecuali bila kawalan runtuh
- Aftercare: Lebih ringkas, lebih dingin — kecuali bila emosi muncul
```

---

### D10. Tiada panduan code-switching/loghat

**Pilihan:** Tambah seksyen "Code-Switching dan Loghat" ke `panduan-bahasa.md`.

**Penerangan:** Watak UK bercakap English, watak Jitra loghat Kedah utara. Dr. Roslana loghat Kelantan. Perlu panduan bila code-switch, bila kembali ke loghat bawah tekanan.

**Contoh:**
```
Code-Switching:
- English → Malay: Bawah tekanan emosi/seksual, watak Melayu kembali ke Malay
- Malay → English: Watak UK yang belajar Malay mula guna Malay bawah intimasi
- Loghat Kedah: Watak Jitra guna loghat utara — "demo", "ketuk", "mana nak"
- Loghat Kelantan: Roslina guna loghat Kelantan kuat bila emosi — "kak oghang"
- Peraturan: Loghat muncul bila emosi tinggi, bukan bila formal
```

---

### D11. TODO belum selesai: Salim & Habibah

**Pilihan:**
- **Salim** = suami Naimah (bukan abang Halimah). Naimah kahwin luar, Salim bukan keluarga Halimah.
- **Habibah** = janda, belum kahwin Jalil. Status "belum kahwin Jalil" kekal — Habibah janda di Bab 01+.

**Penerangan:** Salim ialah suami Naimah, bukan abang Halimah. Naimah ada rumah sendiri (entri #rumahnaimah). Habibah belum kahwin Jalil — status janda kekal, lebih kuat untuk plot (Habibah sunyi, dahaga).

---

## E. GAP DERIA (6 isu)

### E1. Rasa (gustatory) tiada katalog per-watak

**Pilihan:** Tambah katalog rasa per-watak ke `panduan-deria-ruang.md`.

**Contoh:**
```
Katalog Rasa Per-Watak:
- Halimah: Kulit = santan+garam; Ciuman = kopi+pandan; Air mani = masin+kelat
- Rozita: Kulit = manis+peluh; Ciuman = kuih+teh; Air mani = masin
- Maggie: Kulit = lavender+vanilla; Ciuman = wain+kopi; Air mani = masin+kelat
```

---

### E2. Propriosepsi tiada

**Pilihan:** Tambah seksyen propriosepsi ke `panduan-deria-ruang.md`.

**Penerangan:** Propriosepsi = kesedaran badan dalam ruang. Relevan untuk koreografi intim — berat badan, posisi, jarak.

**Contoh:**
```
Propriosepsi:
- Berat badan: Nazri sedar berat dia di atas Halimah — takut terlalu berat
- Jarak: Berapa dekat? Bila sentuh? Bila belum sentuh tetapi sudah dekat?
- Posisi: Tahu di mana tangan, kaki, tanpa lihat — dalam gelap
```

---

### E3. Tiada panduan sensory deprivation

**Pilihan:** Tambah seksyen "Deria Terhalang" ke `panduan-deria-ruang.md`.

**Contoh:**
```
Deria Terhalang:
- Buta (mata tertutup): Sentuhan lebih tajam, bunyi lebih kuat, bau lebih dekat
- Senyap (telinga ditutup): Sentuhan menggentarkan, nafas sendiri kedengaran
- Kekangan (tangan terikat): Hilang kawalan, terima, menyerah
```

---

### E4. Tiada katalog bau Nazri

**Pilihan:** Tambah entri bau Nazri ke `panduan-deria-ruang.md`.

**Contoh:**
```
Nazri:
- Bau Asas: Sabun kampung + peluh muda + kain batik basah
- Bau Terangsang: Peluh muda + testosterone + minyak urut Nek Odah (warisan ilmu)
- Bau Selepas: Peluh + air mani + bau wanita (berlapis — bau pasangan melekat)
```

---

### E5. Tiada panduan "morning after"

**Pilihan:** Tambah seksyen "Pagi Selepas" ke `panduan-kemahiran.md`.

**Contoh:**
```
Pagi Selepas:
- Rutin domestik dikenakan memori: Buat kopi, buat sarapan — tetapi badan masih rasa semalam
- Bau: Bau semalam masih ada — di tilam, di bantal, di kulit
- Pandangan: Pertemuan mata pagi — adakah ia sama? Adakah ia berbeza?
- Senyap: Apa yang tidak dikatakan lebih kuat dari apa yang dikatakan
```

---

### E6. Tiada panduan adegan gagal/terganggu

**Pilihan:** Tambah seksyen "Adegan Terganggu" ke `sistem-adegan-seks.md`.

**Contoh:**
```
Adegan Terganggu:
- Gangguan luar: Telefon berbunyi, pintu diketuk — BREK naik mendadak, GAS turun
- Gangguan dalaman: Satu pihak berhenti — rasa bersalah, takut, menyesal
- Selepas gangguan: Apa yang berlaku? Siapa cakap dulu? Siapa pergi? Siapa tunggu?
- GAS selepas gangguan: Turun, tetapi tidak ke 0 — sisa arousal tinggal, frustrasi
```

---

## F. GAP KATALOG AKTA SEKS (6 isu)

### F1. Kissing (ciuman dalam/panjang) tiada entri

**Pilihan:** Tambah entri **Kissing** ke `katalog-akta-seks.md`.

**Contoh:**
```
Kissing (Ciuman Dalam/Panjang):
- Istilah BM Baku: Ciuman dalam, ciuman panjang
- Signature deria: Bibir lembut, ludah bercampur, nafas hidung, rasa mulut
- GAS: +5-10 (pembuka, bukan klimaks)
- BREK: Rendah (pembuka, bukan penetrasi)
- Tabu: Rendah (tetapi jika ibu/anak — tinggi)
- Fungsi naratif: Pembuka intimasi, ujian sempadan
- Aftercare: Ringan — senyum, pandangan, sentuhan
```

---

### F2. Manual stimulation / fingering tiada entri

**Pilihan:** Tambah entri **Manual Stimulation** ke `katalog-akta-seks.md`.

**Contoh:**
```
Manual Stimulation (Rangsangan Tangan):
- Istilah BM Baku: Rangsangan tangan, jari masuk
- Signature deria: Sentuhan jari, kelembapan, tekstur dalaman, suhu
- GAS: +10-20 (bergantung pada teknik)
- BREK: Sederhana (bukan penetrasi penuh, tetapi intim)
- Tabu: Sederhana (bergantung pada hubungan)
- Fungsi naratif: Eksplorasi, pemanasan, atau seks tanpa penetrasi
```

---

### F3. Mutual masturbation tiada entri

**Pilihan:** Tambah entri **Mutual Masturbation** ke `katalog-akta-seks.md`.

---

### F4. Breast play / nipple stimulation tiada entri

**Pilihan:** Tambah entri **Breast Play** ke `katalog-akta-seks.md`.

---

### F5. Nazri self-pleasure / wet dreams tiada entri

**Pilihan:** Tambah entri **Self-Pleasure (Nazri)** ke `katalog-akta-seks.md`.

**Penerangan:** Seed S23 sebut "mimpi erotis mula datang" — perlu entri katalog.

---

### F6. Akta UK-spesifik tiada

**Pilihan:** Tambah entri untuk akta UK-spesifik: **Shower Sex**, **Desk Sex**, **Semi-Public Sex**.

**Penerangan:** Intermission ada adegan di shower, pejabat, semi-awam — perlu katalog.

---

## RUMUSAN PELAKSANAAN

### Keutamaan 1 (Critical — selesaikan dulu):
1. A1: Rozita = janda (fix watak.md + sampingan)
2. A2-A3: Umur Halimah 48-52, Nazri 18-22 (fix fail sistem)
3. A4-A6: Angela Okonkwo, Natalie 20, Yuki 22 (fix keadaan-watak + Status Terkini)
4. A8-A9: Fix formatting §13, cross-reference Faridah
5. D11: Salim = suami Naimah, Habibah = janda (fix bible-pulang)
6. C5: Halimah klimaks = Perlahan-Menghadap (tambah ke sistem-klimaks)
7. C6: Halimah bau terangsang/selepas (tambah ke panduan-deria)

### Keutamaan 2 (High — selepas critical):
8. B1: Cipta 4 entri lokasi baharu
9. B2: Cipta entri estet Sophia
10. C7-C10: Tambah profil deria/fisiologi/suara/klimaks watak UK
11. C11: Cipta fail dinamik Natalie & Marcus
12. C12-C13: Tambah watak kampung ke dinamik Nazri + tracking Nek Odah
13. C14-C15: Nama suami Roslina + nama anak Maggie/Sophia
14. D1-D4: Tambah konteks ekonomi, tempoh masa, kalendar musim, pokok keluarga

### Keutamaan 3 (Medium — boleh ditangguh):
15. B3-B8: Tambah seksyen dinamik/catatan/ciri/gustatory/adegan/kenangan ke lokasi
16. C1-C4: Kembangkan arc spine, seed tracker, skor, log hubungan
17. D5-D10: Kembangkan harem, fiqh, komuniti Muslim UK, panduan kumpulan/transaksi/code-switching
18. E1-E6: Katalog rasa, propriosepsi, sensory deprivation, bau Nazri, morning after, adegan gangguan
19. F1-F6: Tambah akta seks baharu (kissing, manual, mutual, breast, self-pleasure, UK-spesifik)

---

**Jumlah fail yang perlu dikemas kini:**
1. `watak.md` — A1, A8, A9
2. `watak_sampingan.md` — A1, C14
3. `keadaan-watak.md` — A4, D4
4. `Logs/Status Terkini.md` — A5, A6
5. `sistem-bahasa-tubuh.md` — A2, A3
6. `sistem-jagaan-selepas.md` — A2, A3
7. `katalog-akta-seks.md` — A10, F1-F6
8. `01_bible/lokasi.md` — B1-B8
9. `09_rujukan/panduan-deria-ruang.md` — C6, C7, E1-E4
10. `09_rujukan/panduan-fisiologi.md` — C8
11. `09_rujukan/panduan-bahasa.md` — C9, D10 *(nota 16 Sep: fail tidak pernah wujud; kandungan bahasa kini di 09_rujukan/bahasa/)*
12. `09_rujukan/panduan-kemahiran.md` — D8, D9, E5
13. `09_rujukan/sistem-klimaks.md` — C5, C10
14. `01_bible/sistem-harem.md` — D5
15. `01_bible/sistem-hierarki-tabu.md` — D6
16. `01_bible/sistem-adegan-seks.md` — D8, E6
17. `01_bible/bible-uk.md` — D7
18. `01_bible/bible-pulang.md` — D11
19. `01_bible/premis-struktur.md` — D1, D2, D3
20. `02_dinamik/arc-spine.md` — C1
21. `02_dinamik/seed-tracker.md` — C2
22. `02_dinamik/keadaan-watak.md` — C3, C4, D4
23. `Watak/watak_dinamik/dinamik_nazri.md` — C12
24. `Watak/watak_dinamik/dinamik_keluarga_kampung.md` — C13
25. `Watak/watak_dinamik/dinamik_maggie_sophia.md` — C15
26. **Buat baharu:** `Watak/watak_dinamik/dinamik_natalie.md` — C11
27. **Buat baharu:** `Watak/watak_dinamik/dinamik_marcus.md` — C11
28. `Watak/watak_dinamik/INDEX.md` — C11
29. `Logs/garis_masa.md` — A6 (Yuki umur dalam teks)

**29 fail** perlu dikemas kini atau dicipta.
