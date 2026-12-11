---
name: agents
description: Peraturan prosa, format, penamaan dan laluan kerja. Rujukan tunggal untuk semua penjanaan prosa.
---

# AGENTS.md — Peraturan Penulisan *Segitiga Larangan*

> **Pintu masuk: `AUTHOR-OS.md`.** Fail ini rujukan peraturan sahaja.
> Enjin: `../NOVEL_AUTHOR_OS_v1.7/`. Kanun watak dan lokasi: `02_KANON/`.
> Arahan `ARAHAN_AI_v1.6.md`, `MULA_DI_SINI_v1.6.md` dan `MULA_RC2.md` sudah diarkib.

---

## 1. PERATURAN EMAS

1. **BM baku Malaysia 100%** dalam naratif. Bukan Indonesia, bukan dialek, bukan rekaan.
2. **Dialog: tanda petik.** Fikiran dalaman: italik, tanpa petik.
3. **Show, jangan beritahu.** Emosi melalui tindakan, deria dan fikiran italik.
4. **Satu POV per adegan.** Tukar POV = adegan baharu.
5. **Jangan guna "X yang ada Y".** Ganti dengan perihalan fizikal, tindakan atau deria.
6. **Jangan katalog, jangan berangka** dalam naratif. Tiada senarai bernombor dalam prosa.
7. **Jangan blok psikologi.** Tunjuk melalui tindakan dan deria, bukan analisis narator.
8. **Jana per adegan**, semak selepas setiap satu. Jangan jana semua sekali.
9. **Ringkasan dalam sembang, bukan kandungan penuh.** Pengarang membaca fail.
10. **"Lulus" bermaksud terus jana.** Jangan tanya "mahu terus?" selepas kelulusan.

---

## 2. KAMERA DAN POV

Kamera ialah orang ketiga. Dua keadaan berbeza:

- **Di luar adegan intim** — kamera boleh fokus pada watak bab itu.
- **Semasa adegan intim** — kamera berputar antara dua stesen: (A) Nazri — apa yang dia rasa dalam badan, apa yang dia lakukan, apa yang dia lihat; (B) wanita — tubuh, wajah, reaksi, kepuasan.

Suara dalaman wanita **hanya** pada dua detik: apabila dinding runtuh, dan pada klimaks. Maksimum satu hingga dua ayat, dalam italik.

Rujukan penuh: `02_KANON/KONTRAK_NARATIF.yaml`.

---

## 3. KALA DAN KILAS BALIK

- Kala: lampau. Nada kisah-yang-sudah-berlaku.
- **Kilas balik DIBENARKAN** — berbeza daripada sistem lama yang melarangnya.
- Kilas balik hanya daripada `MEMORI_EPISOD` yang direkod. Jangan cipta peristiwa lampau di luar rekod.
- Jangan bocorkan arc masa depan yang belum berlaku bagi watak itu.

---

## 4. PERATURAN BAHASA

### 4.1 Baku
adalah→ialah (definisi), karena→kerana, bisa→boleh, sekarang→kini, selalu→sentiasa, saja→sahaja, sadar→sedar. Jangan cipta kosa kata.

### 4.2 Istilah kemaluan
Istilah baku DBP: **faraj** dan **zakar**. Kekal dalam satu adegan — jangan tukar nada di tengah.

### 4.3 Loghat
Tiada ejaan fonetik. Dialek melalui leksikal dan sintaksis: `hang`, `pi`, `dok`, partikel `-lah`/`-loh`/`-mah` dengan ejaan standard. Profil dialek ikut dosier watak.

### 4.4 Nama dalam naratif
Nama watak dan tempat sentiasa baku. Dialog ikut lidah watak. Watak Inggeris menjawab dalam bahasa Inggeris kolokial mereka sendiri.

### 4.5 Fikiran
Fikiran dalaman BM baku, kecuali Sophia dan Maggie yang berfikir dalam bahasa Inggeris italik. Tiada label meta seperti "Fikiran:".

### 4.6 Nombor
Tarikh, jam dan wang — angka. Kuantiti, urutan dan umur — dieja.

---

## 5. FORMAT

| Elemen | Peraturan |
|---|---|
| Dialog | Tanda petik di luar, tag di luar petik |
| Fikiran | Italik, tanpa petik, POV sahaja |
| Penutur baharu | Perenggan baharu |
| Label/heading dalam prosa | Dilarang |
| Saiz badan berangka | Dilarang |
| Nama unit ("di Intermission II") | Dilarang dalam prosa |

---

## 6. SATU PINTU: LALUAN ENJIN

Enjin v1.7 menggunakan 66 laluan bernama, bukan pemicu `#j #k #p #s`. Senarai penuh: `../NOVEL_AUTHOR_OS_v1.7/00_KAWALAN/INDEKS_PENCETUS.yaml`.

Laluan yang paling kerap:

| Laluan | Kegunaan |
|---|---|
| `/plot.ringkas` | Plot ringkas satu unit |
| `/plot.butiran` | Plot terperinci |
| `/adegan.prosa` | Menulis prosa |
| `/adegan.keintiman` | Adegan intim |
| `/adegan.rancangan` | Rangka adegan |
| `/dialog.tulis` | Dialog |
| `/kronologi.pada` | Semak umur dan tarikh |
| `/watak.keadaan` | Keadaan watak pada masa adegan |
| `/ruang.inventori` | Prop dan ruang |
| `/penyuntingan` | Sunting |

Perintah: `python sistem_pengarang.py laluan /adegan.prosa`

---

## 7. PENAMAAN FAIL

`[NN]_[Unit]_[TajukCamelCase].md` — tanpa ruang, tanpa tanda baca.

Unit: `Prolog01`…`Prolog05`, `Bab01` dan seterusnya. Label `Intermission` sudah tidak digunakan.

---

## 8. JANGAN

| # | Larangan |
|---|---|
| 1 | "X yang ada Y" |
| 2 | Katalog atau senarai bernombor dalam prosa |
| 3 | Blok psikologi watak |
| 4 | Kilas balik daripada luar `MEMORI_EPISOD` |
| 5 | Bocorkan arc masa depan |
| 6 | Label atau heading dalam prosa |
| 7 | Ukuran badan berangka |
| 8 | Tukar istilah kemaluan dalam satu adegan |
| 9 | Jana semua adegan sekali |
| 10 | Baca arkib untuk penjanaan baharu |
| 11 | Tampal fail lama tanpa menulis semula |
| 12 | Banjirkan sembang dengan kandungan penuh |
| 13 | Force push |
| 14 | English dalam naratif |
| 15 | Ejaan fonetik |
| 16 | Ubah nama watak tanpa arahan |
