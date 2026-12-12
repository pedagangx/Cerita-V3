# PEMBETULAN EKONOMI — PINDAAN 2 (SELEPAS CABARAN PENGARANG)

**Status:** untuk kelulusan. Belum dilaksana.
**Kaedah:** setiap cabaran dijawab dengan fail dan baris; pengiraan ditunjuk, bukan diteka.

---

## 1. Cabaran A — bapa Aisyah dan Balqis

**Anda betul.** Saya semak: medan `bapa` di peringkat atas kedua-dua dosier **kosong**, Rashid
hanya muncul dalam blok `keluarga`. Itu cacat kerana:

- Penulisan kemudian membaca medan atas, bukan blok dalam.
- Ejaan "Balqis" dan "Aisyah" kekal tanpa patronimik, sedangkan watak lain berpatronimik.
- `uji_nasab` lulus kerana ia membaca blok `keluarga` — jadi ia **menyembunyikan** cacat ini.

**Pembetulan:** `bapa: Rashid bin Manaf (WATAK-030)` di atas; nama penuh menjadi
**Aisyah binti Rashid** dan **Balqis binti Rashid**. Ujian `uji_nasab` diperluas supaya
membaca medan atas juga, bukan hanya blok keluarga.

Hashimah berkahwin Rashid (030) — sah dalam `KEADAAN_HUBUNGAN`: *"Berkahwin dengan Rashid
(pemandu lori jarak jauh; pulang hanya antara perjalanan, jadual tidak tetap)"*. Jadi suami
Hashimah memang bapa mereka dan memang nasab kepada mereka.

**Satu lagi yang terjumpa:** luka Aisyah "kakaknya dikahwinkan tanpa merisik" — tetapi dia
**anak sulung** (peranan: *sepupu sulung Nazri, anak sulung Hashimah*). Luka Balqis pula
berulang dengan Aisyah ("takut memilih"). Cadangan:

- Aisyah: ibunya dikahwinkan muda dan dia melihat ibunya menanggung suami jarak jauh; dia
  mahu dibuktikan sebelum menerima.
- Balqis: dia satu-satunya yang belum terikat; dia memerhati kerana takut mengulangi ibu.

---

## 2. Cabaran B — tahun berkhidmat guru

**Anda betul, ia boleh dikira.** Umur dalam rekod: Rohani 31 (lahir 18 Jun 1964), Aminah 33
(lahir 5 Mac 1963). Umur biasa mula mengajar selepas maktab: 21–22.

| Watak | Umur | Mula ajar | Tahun berkhidmat 1996 |
|---|---|---|---|
| 008 Rohani | 31 | 22 (1986) | **9 tahun** |
| 009 Aminah | 33 | 22 (1985) | **11 tahun** |

**Gaji:** kanun `gaji_asas_1996.guru_sekolah` = RM900–1,400. Sembilan dan sebelas tahun
menghampiri siling, bukan permulaan. Jadi **kedua-dua RM1,400**, iaitu siling kanun.

Rohani juga guru Matematik/Perakaunan T6 — elaun mata pelajaran kritikal zaman itu wujud
(RM100–150). Anggap RM150, jumlah RM1,550.

**Ini mengubah angka saya sebelum ini dua kali:** mula-mula RM2,400 (terlalu tinggi), kemudian
RM1,100 (terlalu rendah kerana saya anggap guru baru). RM1,400 + elaun ialah yang berasas.

Aminah tiada elaun kritikal (Pendidikan Islam), kekal **RM1,400**.

---

## 3. Cabaran C — Roslina

**Anda betul, dan dosiernya lebih teruk daripada yang saya sangka.** Tiga percanggahan:

| Medan | Isi sekarang | Betul |
|---|---|---|
| `status_hubungan` | **Bujang** | Berkahwin; suami di Malaysia |
| suami | **tiada medan langsung** | Perlu ditambah |
| `pekerjaan` | "Graduate Teaching Assistant + calon PhD" | GTA kerana **master**, bukan PhD |

`psikologi_intim` hampir kosong — `dorongan_yang_membuka: ''`, `tabu: —`, `peraturan_seks: —`.
Sedangkan `panduan-kemahiran.md` **sudah** menulis dinamiknya: *"Roslina — suis… perlindungan,
akses, atau rahsia"*.

**Pembetulan dicadangkan:**

- Jawatan: **Pegawai MARA (Atase Pendidikan / Counsellor)**, menjaga pelajar tajaan; GTA di
  King's kerana menyambung master.
- Suami: berkahwin **sebelum** ke London; berjauhan **2 tahun**; pulang **setahun sekali**.
- Luka: jauh dari suami; rindu belaian dan zakar yang sebenar; telefon on-call menjadi
  pengganti — dan menjadi punca rasa bersalah apabila Nazri masuk.
- Vokal/signature: panggilan on-call (suara ditekan, bantal menutup mulut), kemudian
  perbezaan antara suara telefon dan suara dalam bilik.
- `status_hubungan`: **Berkahwin (jarak jauh)**.

---

## 4. Cabaran D — pengangkutan (bahagian kanun yang kosong)

**Anda betul bahawa kanun `pengangkutan` kosong.** Tetapi fakta **sudah** bertaburan dalam
fail lokasi dan dosier, dan saya patut mengumpulnya:

| Bukti | Fail |
|---|---|
| "stesen bas dalam jarak berjalan (bas kampung terakhir ~5 ptg)" | LOK-023 |
| "Bunyi bas Jitra–Kuala Kedah" | LOK-020 |
| Halimah berbasikal; Farah bermotosikal dan berkereta; Megat berkereta; Faridah berkereta; Rashid dan Lokman memandu lori | dosier 003, 010, 032, 033, 030, 028 |

Maksudnya: **penduduk felda bergantung pada bas kampung yang terakhir pukul 5 petang.**
Selepas itu tiada pengangkutan awam. Ini bukan hiasan — ia mengawal siapa boleh keluar malam
dan siapa terperangkap.

**Lapisan yang patut diisi dalam kanun ekonomi:**

- Bas kampung: tambang 40–60 sen; terakhir 5 petang; tiada Ahad petang.
- Basikal: Halimah; jarak 10 minit ke R001.
- Motorsikal: Farah sahaja antara B1 — jadi dia satu-satunya yang bebas datang tanpa menumpang.
- Kereta: Megat dan Faridah (bandar). Rohani dan suami berkereta; Aminah bergantung pada
  kereta suami dan **bas** bila dia tiada.
- Lori: Rashid (syarikat), Lokman (ikan).

**Akibat ekonomi:** Faridah RM550 tidak mampu Saga baharu RM30,000. Kereta terpakai
~RM12,000, ansuran RM180–220, iaitu 33–40% gajinya — itulah sebab bakinya kecil.

---

## 5. Angka lain yang dibetulkan (berasas kanun)

| Watak | Lama | Baharu | Sebab |
|---|---|---|---|
| 002 Saodah | RM300 | RM500 (bidan RM300–600 + urut) | kanun bidan |
| 013 Margaret | RM5,200 | £2,000 | jurubank, bukan pengarah urus |
| 014 Sophia | RM3,000 | £3,000 sewa estet | bangsawan, estet susut |
| 015 Amirah | RM900 | RM2,000 (elaun MARA + keluarga) | nota anda |
| 016 Roslina | RM1,400 | £850 MARA + £300 GTA = £1,150 | dua punca |
| 017 Angela | RM3,400 | £1,800 | pensyarah UK |
| 037 Dato' Razali | RM6,500 | RM18,000 | pemilik syarikat |
| 022 Mariana | RM0 / −1,800 | elaun runcit RM1,800 | bukan defisit |
| 032 Megat | baki 700 | baki 400 | tolak nafkah RM300 |

Mata wang London: semua £ dengan `mata_wang: GBP`.

---

## 6. Yang saya masih perlu daripada anda

1. Sahkan gaji guru RM1,400 + elaun T6 RM150 — diterima?
2. Roslina: nama suami dan pekerjaannya?
3. Farah: gaji pengurus felda, angka anda?
4. Dato' Razali RM18,000 — diterima?
5. Tarif bas 40–60 sen — terima atau angka anda?

---

## 7. Satu kelemahan proses yang saya akui

`uji_nasab` saya menulis semula blok `keluarga` sahaja, jadi ia lulus walaupun medan `bapa`
kosong. Ujian yang tidak menangkap cacat sebenar lebih buruk daripada tiada ujian.

**Kelulusan:** [ ] Terima semua / [ ] Terima sebahagian (tandakan) / [ ] Bawa semula
