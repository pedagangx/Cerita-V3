# EMPAT KEPUTUSAN — KETERANGAN LENGKAP

Dokumen ini menggantikan bahagian 3-6 `PILIHAN-VA003.md` dengan keterangan penuh. Setiap
keputusan disertakan: fakta pada fail, apa yang bergantung padanya, setiap pilihan dengan
kesan, dan cadangan saya dengan sebab.

Saya tidak memilih. Tetapi saya berhujah.

---

# KEPUTUSAN 1 — Harga tiket wayang (LOK-023 lawan PANDUAN_EKONOMI)

## Fakta

Dua kanun menyebut harga berbeza untuk barang yang sama nama:

| Fail | Nilai | Bila ditulis |
|---|---|---|
| `PANDUAN_LOKASI/BANDAR_JITRA/LOK-023` | `tiket RM2.50` (dua kali) | fail asas `84cfb72` |
| `PANDUAN_EKONOMI_DAN_KELAS_SOSIAL` | `tiket_wayang: RM6.00-7.00` | senarai harga 1996 |

Harga RM2.50 tidak direka oleh AI. Ia sudah ada dalam fail asas pertama projek, dalam
penerangan fizikal yang terperinci tentang panggung itu.

## Apa yang menentukan jawapannya

LOK-023 bukan panggung moden. Ia **panggung moreng** — deskripsi penuh fail:

- "panggung moreng satu tingkat era 1996"
- "~300 kerusi kayu berlapik kain rosak"
- "TIADA air-cond (panggung moreng zaman VCD, hampir nazak)"
- "poster filem lama pudar"
- "filem lama yang pasti laku ditayang semula"

Fail itu menulis panggung ini sebagai tempat yang hampir mati, bukan pawagam berhawa
dingin. Harga RM2.50 konsisten dengan gambaran itu. RM6-7 lebih mirip panggung moden di
bandar besar, atau pawagam yang masih hidup.

Senarai harga ekonomi pula tidak menyatakan ia untuk panggung jenis apa.

## Pilihan

**A — Kekalkan RM2.50 sahaja.** Betulkan ekonomi kepada `RM2.50`.
Kesan: satu angka seluruh kanun, tiada percanggahan. Tetapi kehilangan maklumat bahawa
panggung bandar besar mungkin berbeza.

**B — Dua harga mengikut jenis panggung.** RM2.50 untuk panggung moreng, RM6-7 untuk
panggung moden.
Kesan: kedua-dua fakta jadi benar. Perlu satu baris dalam ekonomi menamakan jenisnya.
Risiko: jika tiada panggung moden dalam cerita, angka RM6-7 kekal tidak dipakai.

**C — Kekalkan RM6-7, betulkan LOK-023.**
Kesan: hanya jika anda percaya panggung Jitra 1996 memang berharga begitu dan deskripsi
"moreng nazak" salah.

**D — Buang harga terus.** Hanya "murah".
Kesan: hilang ketepatan; tidak sesuai dengan kanun lain yang semua berangka.

## Cadangan saya: B

Sebab: dua-dua fail betul pada konteksnya sendiri. LOK-023 menggambarkan satu panggung
tertentu yang hampir mati; RM2.50 masuk akal di situ. Ekonomi pula senarai umum, dan
panggung moden di Alor Star atau Pulau Pinang memang berbeza harga. Menyatukan kepada satu
angka memaksa satu fail berbohong.

Jika anda tidak mahu kerumitan, A ialah pilihan paling bersih — tetapi tulis dalam
LOK-023 bahawa panggung ini lebih murah daripada panggung bandar, supaya pembaca faham.

---

# KEPUTUSAN 2 — Sempadan FASA-1

## Fakta

`PETA_FASA_LOKASI` menulis FASA-1 sebagai `Mei 1996 - Ogos 1996`.

Tetapi `TAKWIM_KRONOLOGI` menulis:

- `1996-04-28 (Ahad) subuh` — "PROLOG DIBUKA. Nazri berumur 18 tahun 2 bulan. JAM_INDUK bermula di sini."

Jadi cerita bermula 28 April, tiga hari sebelum Mei. Satu fasa tidak boleh bermula selepas
prolog.

## Apa yang menentukan

Fasa lokasi ialah alat **penekanan tempat**, bukan kalendar. Ia menjawab "di mana cerita
berada", bukan "bila". Nota `nota_sempadan` yang saya tambah sudah menulisnya begitu — tetapi
nota itu jawapan saya, bukan keputusan anda.

## Pilihan

**A — Sempadan kekal Mei-Ogos; prolog diisytiharkan di luar fasa.**
Kesan: fasa bermula Mei kerana penekanan tempat memang bermula di rumah Nek pada Mei.
Prolog (28 April) di luar fasa. Perlu nota jelas supaya tiada yang menyangka bab terlepas.

**B — FASA-1 bermula 28 April.**
Kesan: angka sepadan bulat-bulat dengan JAM_INDUK. Tetapi tarikh mula fasa bercampur dengan
tarikh cerita; andaian "setiap peristiwa mesti dalam fasa" jadi mudah.

**C — FASA-1 dibuang tarikhnya sama sekali.** Hanya "pembukaan".
Kesan: paling selamat terhadap percanggahan, tetapi hilang keupayaan membanding fasa.

## Cadangan saya: A

Sebab: fasa ini bukan julat masa, ia julat tempat yang berperingkat. Memaksa tarikh mula
fasa menjadi 28 April mengaburkan perbezaan antara "cerita bermula" dan "penekanan tempat
bermula". Nota sempadan sudah menyelesaikan kekeliruan; tinggal anda sahkan.

Nota: ini **tidak** mengubah JAM_INDUK. Prolog kekal 28 April.

---

# KEPUTUSAN 3 — Rumah fakta bagi objek

## Fakta

`DAFTAR_OBJEK_DAN_PROP` kosong sejak 2 Oktober. Saya isi hari ini sebagai **indeks** 819
prop, tetapi hanya tiga medan: id, nama, lokasi. `fungsi` dan `keadaan` semuanya `null`.

Fail `05_KEADAAN/KEADAAN_RUANG_DAN_PERALATAN_ADEGAN_INTIM.yaml` pula sudah ada skema
peralatan penuh — dimensi, bahan, kestabilan, kebersihan, kuasa, bunyi — tetapi
`peralatan: {}` masih kosong.

Jadi sekarang ada dua tempat yang boleh menyimpan objek, dan dua-dua tidak berisi penuh:

| Tempat | Isi |
|---|---|
| `prop` dalam setiap LOK | 819 objek dengan nama, ruang, ciri, keadaan, fungsi, had |
| `02_KANON/DAFTAR_OBJEK_DAN_PROP` | indeks 819 nama + lokasi (saya) |
| `05_KEADAAN/...RUANG_DAN_PERALATAN` | skema peralatan penuh, kosong |

## Apa yang menentukan

Soalan sebenar: **objek itu fakta kekal atau keadaan berubah?**

- Katil dalam LOK-012 dengan ciri "spring berderak" — kekal. Fakta lokasi.
- Katil yang cadarnya sudah dibuka pada satu adegan — berubah. Keadaan.

Kanun menyimpan yang kekal. Keadaan menyimpan yang berubah. Prop LOK sudah menyimpan yang
kekal. Yang berubah belum ada rumah berisi.

## Pilihan

**A — Daftar kekal indeks; keadaan objek kekal dalam prop LOK.**
Kesan: satu rumah fakta (prop), satu indeks carian. Ringan. Tetapi tiada tempat merekod
"katil sudah berderak teruk kerana selalu digunakan" selepas beberapa adegan.

**B — Pindahkan objek ke `05_KEADAAN`.**
Kesan: keadaan berubah boleh direkod. Tetapi prop LOK jadi rujukan sahaja — banyak fail
LOK perlu diubah, dan lokasi langsung hilang butiran fizikalnya.

**C — Daftar kekal indeks; tambah `keadaan_semasa` per objek dalam daftar.**
Kesan: indeks boleh menjejak perubahan. Risiko: daftar jadi tempat kedua menyimpan, dan
boleh bercanggah dengan prop — tepat masalah yang prinsip "satu fakta satu rumah" mahu
elak.

**D — Buang daftar.** Prop LOK satu-satunya tempat.
Kesan: paling sedikit fail. Tetapi carian objek merentas 25 lokasi jadi perlahan, dan
`uji_prop_chekhov` kehilangan tempat merujuk.

## Cadangan saya: A

Sebab: daftar dicipta sebagai **rumah** objek, tetapi sejak awal tidak pernah berisi, dan
sifat-sifat sebenar sudah lengkap dalam prop. Menjadikannya indeks menghormati kerja yang
sudah ada tanpa mencipta salinan kedua.

Tetapi ada satu kelemahan jujur: jika nanti anda perlu tahu "di mana objek X sekarang"
selepas ia berpindah tangan, tiada tempat. Jika itu penting, **C** lebih baik walaupun
lebih berat — asalkan setiap perubahan keadaan ditulis sebagai peristiwa, bukan nilai
tetap dalam daftar.

Jangan pilih B kecuali anda bersedia mengemas 25 fail LOK sekali gus.

---

# KEPUTUSAN 4 — Nama resmi ilmu

## Fakta

`KANUN_ILMU` memakai "Ilmu Warisan" sementara. Empat cabang: penunduk, pemanis, penaik aura,
pengasih. Satu-satunya watak yang mengamalkan sepenuhnya ialah Nazri; Saodah pengajar.

Nama muncul dalam prosa bila watak bercakap tentangnya, dan dalam naratif bila menjelaskan
mengapa orang tunduk.

## Apa yang menentukan

Nama itu harus:

1. berbunyi seperti orang kampung Jitra 1996 menyebutnya, bukan istilah moden;
2. tidak membocorkan mekanik (jangan sampai watak berkata "ilmu penunduk" lalu pembaca
   terus faham segalanya);
3. tidak sama dengan istilah sedia ada yang maksudnya lain (mis. "ilmu kebal", "ilmu hitam").

## Pilihan

**A — Ilmu Warisan.**
Kesan: neutral, menekankan penurunan nenek ke cucu, tidak mendedahkan mekanik. Kelemahan:
agak abstrak untuk lidah kampung.

**B — Ilmu Pusaka.**
Kesan: lebih dekat dengan pertuturan Melayu kampung berbanding "warisan"; bermaksud barang
yang ditinggalkan orang mati, jadi ada berat. Kelemahan: sedikit sebelah "benda".

**C — Ilmu Nenek / Ilmu Nek Odah.**
Kesan: paling manusia dan paling kampung; terus menunjuk pengajar. Kelemahan: mengikat nama
kepada satu watak — jika ilmu tersebar lebih jauh, nama jadi janggal.

**D — Ilmu Turunan.**
Kesan: menekankan garis darah. Kelemahan: hampir sama abstrak dengan A.

**E — Tanpa nama resmi.** Watak menyebut cabang sahaja ("pemanis", "penunduk").
Kesan: paling sebenar — orang kampung mungkin tidak menamakan keseluruhan set. Kelemahan:
naratif sukar menjelaskan satu benda yang tidak bernama.

## Cadangan saya: E, dengan B sebagai ganti jika anda mahu satu nama

Sebab: orang yang mewarisi empat jenis ilmu berbeza tidak semestinya menamakan himpunannya.
Mereka menyebut yang sedang dipakai. Membiarkannya tanpa nama resmi menjadikan dunia lebih
benar, dan KANUN_ILMU tetap berfungsi sebagai rumah teknikal.

Jika anda mahu satu nama tetap, **B (Ilmu Pusaka)** paling masuk lidah kampung dan paling
berat maknanya. **A** selamat tetapi hambar; **C** bagus untuk Bahagian 1 tetapi menjemput
masalah kemudian.

---

# Ringkasan cadangan

| # | Keputusan | Cadangan | Sebab satu baris |
|---|---|---|---|
| 1 | Harga wayang | B — dua harga ikut jenis panggung | Dua fail benar pada konteksnya; satu angka memaksa satu berbohong |
| 2 | Sempadan FASA-1 | A — Mei kekal, prolog di luar fasa | Fasa ialah tempat, bukan kalendar; JAM_INDUK tidak berubah |
| 3 | Rumah objek | A — kekal indeks, keadaan dalam prop | Menghormati 819 prop sedia ada tanpa salinan kedua |
| 4 | Nama ilmu | E — tanpa nama resmi (atau B) | Orang kampung menyebut cabang, bukan himpunan |

# Cara menjawab

Cukup tulis, contohnya: `1B 2A 3A 4E`, atau `ikut semua cadangan`, atau ubah mana-mana.
Selepas jawapan, saya laksana dan kemas kini semua fail yang berkaitan dalam satu komit.
