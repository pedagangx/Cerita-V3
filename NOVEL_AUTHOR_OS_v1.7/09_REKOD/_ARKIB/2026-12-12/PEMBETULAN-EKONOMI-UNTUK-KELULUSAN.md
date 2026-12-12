# PEMBETULAN JADUAL EKONOMI — UNTUK KELULUSAN

**Sebab dokumen ini:** jadual terdahulu separuh masak. Angka ditulis tanpa merujuk
`02_KANON/PANDUAN_EKONOMI_DAN_KELAS_SOSIAL.yaml` yang **sudah diluluskan dan dikunci** 2026-11-28.
Kanun itu menyenaraikan gaji guru RM900–1,400, pekerja ladang RM8–12 sehari — jadual saya
menulis guru RM2,400 dan ladang RM12–15. Semua angka di bawah kini berpangkal kanun.

**Peringatan:** kanun itu sendiri ada bahagian **kosong** (`perumahan`, `pengangkutan`,
`kewangan_institusi`, `kelas_penanda`). Itu ialah jurang sebenar dan perlu diisi kelak.

---

## A. Angka yang saya salah dan pembetulan berasas kanun

| Watak | Salah (jadual lama) | Betul | Asas |
|---|---|---|---|
| 008 Rohani | RM2,400 guru | **RM1,100** (guru lama, gaji max kanun RM1,400 tolak elaun) | gaji guru RM900–1,400 |
| 009 Aminah | RM2,500 guru | **RM1,250** | sama |
| 027 Salim | RM12–15/hari ×22 = RM320 | **RM240** (RM10 × 24 hari; kanun RM8–12) | pekerja ladang RM8–12 |
| 028 Lokman | RM650 | **RM480** (untung harian RM16 × 30) | untung ikan, bukan gaji |
| 029 Jalil | RM380 | **RM280** | upah kebun |
| 024 Najmuddin | RM420 | **RM300** | upah ladang tetap |
| 032 Megat | "gaji FELDA RM1,900" | **RM1,650 pokok + RM250 elaun = RM1,900** | A19 terima angka ini |
| 035 Haji Osman | RM450 elaun | **RM300 elaun + RM100 sumbangan** | elaun imam |
| 002 Saodah | RM300 | **RM400** (bidan kanun RM300–600 + urut) | kanun bidan |
| 023 Hashimah | RM700 upah | **RM900** | penjahit tetap (anda betulkan) |
| 013 Margaret | RM5,200 | **£2,200** (RM9,020 @ RM4.10/£) | jurubank, bukan pengarah urus |
| 014 Sophia | RM3,000 | **£2,800** sewa estet | bangsawan, estet susut |
| 015 Amirah | RM900 biasiswa | **RM2,000 = elaun MARA + wang keluarga** (anda betulkan) | nota anda |
| 016 Roslina | RM1,400 | **£750** (RM3,075) GTA | GTA bukan pensyarah |
| 017 Angela | RM3,400 | **£1,900** (RM7,790) pensyarah | pensyarah UK |
| 037 Dato' Razali | RM6,500 | **RM12,000** | korporat pemilik, kanun tak had |
| 018 Yuki | RM700 | **£450** (RM1,845) | biasiswa pelajar |

**Mata wang:** semua watak London mesti ada `mata_wang: GBP` dan angka dalam £. Jadual lama
mencampur RM dan £ tanpa penanda.

---

## B. Cacat data yang perlu dibetulkan tanpa mengira angka

1. **001 Nazri — sumber salah.** Jadual menulis "tanggungan Nek Odah". Kanun: dia tinggal
   di rumah Nek Odah/Rumah Halimah, dan anda sahkan ibu hanya melawat 2 kali seminggu
   (dia dibesarkan nenek). Sumber: **tanggungan Nek Odah, ibu melawat**.
2. **003 Halimah hutang:** "rumah milik megat" — betul, tetapi perlu nyatakan Megat masih
   membayar ansuran; Halimah tidak menyumbang.
3. **005 Habibah baki aritmetik:** RM900 − RM450 ≠ RM250. Betulkan kepada **RM350**.
4. **011, 012, 024, 025, 027, 028, 029, 030, 031, 033, 035, 039, 041 — `sumber: None`.**
   Semua perlu diisi.
5. **038 Aisyah & 040 Balqis — `Nasab?`** Milik Hashimah + Rashid. Aisyah berkahwin Zamri.
   Bukan "Nasab?" lagi.
6. **022 Mariana baki −RM1,800** tanpa pendapatan. Beri **elaun runcit RM1,800** supaya
   bukan defisit; bukan pendapatan kerja.
7. **Hutang yang direka tanpa asas kanun:** "ansuran kereta" Faridah (kanun hanya senaraikan
   Proton Saga RM30,000 — tiada ansuran kereta untuk kerani RM550). Buang atau tegaskan.

---

## C. Percanggahan watak/luka yang saya temui

| Isu | Bukti | Cadangan |
|---|---|---|
| **038 Aisyah** — luka "kakaknya dikahwinkan tanpa merisik" | Dia **anak sulung** Hashimah | Tukar kepada "adiknya Balqis bebas, dia terikat lebih awal" atau "ibunya mengahwinkan dia kerana tangkapan" |
| **023 Hashimah** — jadual tulis "belum berkahwin" | **Sudah berkahwin Rashid**, anak dua (038, 040) | Luka baharu: suami jarak jauh, rumah kosong, dia mengukur untuk menutup sepi |
| **016 Roslina** — jadual tulis "bersuami pada 35" | Tiada medan suami langsung | Sahkan: berkahwin atau tidak? |
| **010 Farah** — "menemani ibu menjual bahulu" | Dia pelajar T6, bukan penjaja | Kekalkan; tetapi jadikan "hujung minggu" sahaja |
| **008 Rohani** — "sudah mengajar lama" | Peranan: guru **mulai Mei 1996** (kelas Nazri) | Berapa tahun sebenarnya? Perlu angka anda |
| **009 Aminah** — jadi isteri ustaz penceramah politik | KEADAAN_HUBUNGAN: "penceramah politik" | Jadual tulis "ustaz" sahaja — tambah "politik" |
| **032 Megat** — baki RM700 | Selepas nafkah RM300 kepada Halimah | Baki sebenar RM400 |
| **006 Naimah** — "tidak berani bercerai kerana tiada tempat pulang" | Rumah milik Salim? | Sahkan; kalau ya, itu sebab dia kekal |

---

## D. Soalan yang saya tidak boleh jawab sendiri

1. **Gaji sebenar guru** — kanun beri julat RM900–1,400. Rohani dan Aminah berapa tahun
   berkhidmat? Tanpa itu angka tepat tak boleh dikira.
2. **Roslina berkahwin?** Kanun senyap; anda sebut "bersuami".
3. **Farah RM1,850** — gaji pengurus felda tidak ada dalam kanun. Angka anda?
4. **London** — kanun tiada harga London 1996. Terima angka £ anggaran saya, atau beri sumber?
5. **Dato' Razali RM12,000** — pemilik syarikat; kanun tiada kategori. Angka anda?

---

## E. Yang sudah betul dan tidak diusik

- 004 Rozita RM650/170 — konsisten jualan ikan.
- 007 Wahida RM450 — elaun imam + sumbangan.
- 021 Alia RM1,200 — gaji kerajaan ijazah (kanun RM1,200 tepat).
- 026 Suraya RM900 — guru permulaan (kanun RM900) tepat).
- 033 Faridah RM550 — kerani (kanun SPM RM600, RM550 munasabah).
- Gaji tentera Najmi RM780 — tiada dalam kanun; munasabah.

**Tanda kelulusan:** [ ] Terima semua / [ ] Terima sebahagian (tandakan) / [ ] Bawa semula
