---
name: panduan-semakan
description: Protokol semakan + checklist lengkap (pra-jana, semak plot, semak prose, pasca-jana). Baca sebelum dan selepas setiap janaan.
---

# PANDUAN-SEMAKAN — Protokol Semakan & Checklist

> **Baca sebelum dan selepas setiap janaan.**

---

## A. PRA-JANA (Sebelum Mula)

- [ ] Baca AUTHOR-OS.md boot sequence
- [ ] Semak STATE.md — status unit semasa
- [ ] Semak UNRESOLVED-THREADS.md — benah gantung
- [ ] Semak fakta-kanon.md — nama/umur watak
- [ ] Semak arc-spine.md — arc watak untuk unit ini
- [ ] Semak seed-tracker.md — benih aktif
- [ ] Semak skor-tabu.md — skor penerimaan semasa watak
- [ ] Semak cheat-sheet-watak.md — panggilan fasa, aftercare, bau, vokal per watak
- [ ] Baca rujukan RELEVAN ikut fasa (lihat AUTHOR-OS §2 router)
- [ ] Jika unit ada adegan intim: baca validator-adegan-intim.md — apa dah dipakai per watak = larangan ulang
- [ ] Pastikan model = letta/auto (bukan free tier)
- [ ] Jangan baca fail arkib (13_Archives/) untuk janaan
- [ ] Jangan baca fail cerita lama (kecuali pengguna arah)

---

## B. SEMAK PLOT RINGKAS (Fasa A)

> Bacaan rujukan fasa ni: ikut router AUTHOR-OS §2 (satu sumber — jangan salin senarai di sini).

### Lapisan 1 — Universal
- [ ] Logline 1 ayat
- [ ] Arc per watak 1 baris setiap
- [ ] Sequence/adegan list (aliran tematik, bukan katalog berangka)
- [ ] Konflik/tabu/tema dinyatakan
- [ ] Benih/threads dikenal pasti
- [ ] Konsisten arc-spine (watak arc, pergerakan unit)
- [ ] Konsisten fakta-kanon (nama, umur, lokasi, jarak)
- [ ] Tiada watak masa depan sebelum diperkenalkan
- [ ] Tiada katalog/berangka dalam alur

### Lapisan 2 — Fasa A
- [ ] Aliran tematik (bukan senarai adegan mekanikal)
- [ ] Setiap pergerakan ada nafas, deria, psikologi
- [ ] Word count: 800-1,200 (maksimum 1,500)
- [ ] Grep SENARAI-KATA.md — hit naratif = 0 sebelum hantar

---

## C. SEMAK PLOT TERPERINCI (Fasa B)

> Bacaan rujukan fasa ni: ikut router AUTHOR-OS §2.

### Lapisan 1 — Universal
- [ ] PEMICU AUTO: format `PEMICU AUTO: #k, #g, #e` di setiap adegan
- [ ] CL[XX]: sequential, reset per fail, cadangan spesifik (bukan dokumentasi)
- [ ] POV: specified per adegan
- [ ] Beat: apa berlaku (bukan apa dirasa)
- [ ] Konsisten arc-spine
- [ ] Konsisten seed-tracker (benih ditanam/dituntun/diakui)
- [ ] Konsisten fakta-kanon
- [ ] Tiada watak masa depan sebelum diperkenalkan
- [ ] Tiada katalog/berangka dalam alur

### Lapisan 2 — Fasa B
- [ ] Deria hints ≥2 per adegan
- [ ] Risiko ≥1 per adegan
- [ ] Seeds ditanam/dituntun (SXX dirujuk)
- [ ] Tahap seks jika intim (penuh/sederhana/berulang kecil) — ikut skor-tabu semasa watak
- [ ] Jika ada adegan intim: semak validator-adegan-intim.md — jangan rancang ulang apa dah dipakai per watak
- [ ] Peralihan type jika transisi
- [ ] Word count: minima 3,200 (keras) / had tengah 4,000 / melebihi 5,000 dibenarkan bila adegan menuntut perincian (ketetapan pengarang 28–30 Nov 2026)
- [ ] Per-adegan: 150-300 patah
- [ ] Grep SENARAI-KATA.md — hit naratif = 0 sebelum hantar

---

## C2. SEMAK KUNCI PLOT (Fasa C — Selepas Lulus Plot Terperinci)

- [ ] Kemas kini STATE.md — status unit → "Plot Dikunci"
- [ ] Kemas kini CHAPTER-MEMORY.md — rekod keputusan + alasan
- [ ] Kemas kini seed-tracker.md — benih baharu ditambah, status dituntun
- [ ] Kemas kini arc-spine.md — arc watak dikemaskini jika perlu
- [ ] Kemas kini skor-tabu.md — sejarah skor jika adegan intim dirancang
- [ ] Kemas kini garis_masa.md — Konteks Unit (musim/waktu/suasana)
- [ ] Kemas kini keadaan-watak.md — bila status/hubungan watak berubah
- [ ] JANA RINGKASAN UNIT — 11_Draft/Ringkasan-<Unit>.md (konteks + fakta kanon kritikal + skor + benih + hujung unit lepas + contoh emas) — Fasa D mula dengan baca fail ni
- [ ] Fail plot dipindahkan dari draft ke struktur akhir
- [ ] Commit + push ke kedua-dua remote

---

## D. SEMAK PROSE (Fasa D — Per Adegan)

> Bacaan rujukan fasa ni: ikut router AUTHOR-OS §2 (Ringkasan Unit dah gantikan 5 bacaan teras).

- [ ] Mula dengan baca Ringkasan Unit (bukan rekonstruksi dari ingatan)
- [ ] Selepas setiap adegan: grep SENARAI-KATA.md (09_rujukan/) — hit naratif = betul sebelum sambung

### Lapisan 1 — Universal (semua adegan)
- [ ] ≥3 deria berbeza (lihat, dengar, sentuh, bau, rasa)
- [ ] Dialog: tanda petik sahaja (TIADA italik dialog)
- [ ] Fikiran dalaman: italik langsung (POV sahaja, tiada label meta)
- [ ] Show-don't-tell (tunjuk emosi melalui tindakan/deria, bukan naratif)
- [ ] BM Baku 100% (tapis: tapi→tetapi, sekarang→kini, saja→sahaja)
- [ ] Tiada "yang ada" (grep selepas jana)
- [ ] Tiada katalog/label/berangka dalam naratif
- [ ] Tiada blok psikologi watak
- [ ] POV konsisten (satu per adegan)
- [ ] Tiada English dalam naratif
- [ ] Tiada ejaan fonetik (r→q)
- [ ] Tiada ukuran badan berangka
- [ ] Tiada kilas balik (naratif maju ke hadapan sahaja)
- [ ] Nama watak betul (Nazri, bukan Nzari)
- [ ] Tiada corak "Dua X yang..." berulang (≥3 kali)
- [ ] Tiada corak "Kuasa dari..." berkatalog (senarai berulang)
- [ ] Tiada ayat pendek berturutan >3 (corak repetitif)
- [ ] Tiada motif ulangan >3 (pengenalan + peneguhan + klimaks = maksimum)

### Lapisan 2 — Jenis adegan
- [ ] Transisi: perubahan masa/ruang jelas, 1-2 deria dominan
- [ ] Dialog: loghat konsisten, setiap penutur perenggan baru
- [ ] Pengajaran: proses terasa, amal kelihatan, deria tubuh

### Lapisan 3 — Intim/seks

**Penuh (first time / milestone):**
- [ ] Semua 18 langkah formula (7 tahap pendekatan, rounds, aftercare, POV bergilir)
- [ ] 800-1500 patah
- [ ] Pendekatan + eskalasi (mata → muka → leher → bahu → pinggang → paha → inti)
- [ ] Peta anggota per posisi (capaian sahaja, tiada mustahil)
- [ ] Emosi masuk + arc emosi + kebutuhan emosi
- [ ] Panggilan intim ikut fasa skor
- [ ] Aftercare dinamik (per profil watak)
- [ ] Deria ruang (≥2 elemen berperanan)
- [ ] Cemburu (jika relevan)
- [ ] Ringkasan adegan lengkap (posisi, emosi, selepas, cemburu, ayunan, tabu pecah)

**Sederhana (hubungan terbina, masih berkembang):**
- [ ] Emosi, kebutuhan, posisi, irama, aftercare, deria ruang
- [ ] Cara mula, cemburu, thrill (jika tiada pencetus — boleh ringkas)
- [ ] 500-800 patah

**Berulang kecil (ritual, established):**
- [ ] Posisi, irama, aftercare, 1 perbezaan dari biasa
- [ ] Pendekatan, eskalasi, risiko (boleh ringkas)
- [ ] 300-500 patah

---

## E. SEMAKAN AKHIR (Fasa E2 — Selepas Semua Adegan Digabung)

- [ ] Jalankan GREP PENUH dari SENARAI-KATA.md (09_rujukan/) — semua kategori (Indonesia→Baku, English naratif, corak dilarang); hit naratif = 0
- [ ] Semak ejaan nama watak (Nazri, Nek Odah, Rozita, Habibah, Halimah)
- [ ] Semak dialog ada tanda petik `\"...\"` (tiada italik dialog)
- [ ] Semak fikiran ada italik `*...*` (tiada tanda kutip)
- [ ] Semak tiada label meta (\"Fikiran:\", \"Maggie berfikir:\")
- [ ] Semak tiada blok nota/template tertinggal
- [ ] Semak tiada katalog berangka (\"Minggu pertama:\", \"PUSING 1/2/3\")
- [ ] Semak motif ulangan ≤3 (pengenalan, peneguhan, klimaks)
- [ ] Semak ayat pendek berturutan ≤3 (maksimum untuk penekanan)
- [ ] Semak corak "Dua X yang..." tidak berulang ≥3 kali
- [ ] Semak corak "Kuasa dari..." tidak berkatalog
- [ ] Semak word count per-bab ≥3,000 patah
- [ ] Semak konsistensi alur (tiada langkau, tiada tukar nama)
- [ ] Semak tiada watak masa depan dalam naratif
- [ ] Simpan ke fail .md
- [ ] Commit + push ke kedua-dua remote

---

## E2. SEMAK KUNCI PROSE (Fasa E — Selepas Lulus Prose)

- [ ] Prose dipindahkan ke 00_cerita/ sebagai fail dikunci
- [ ] Kemas kini STATE.md — status unit → "Prose Dikunci"
- [ ] Kemas kini CHAPTER-MEMORY.md — rekod keputusan + alasan
- [ ] Kemas kini logs-kerja.md — append tarikh, apa dibuat, commit hash
- [ ] Kemas kini skor-tabu.md — sejarah skor selepas adegan intim
- [ ] Kemas kini seed-tracker.md — benih dituntun/diakui
- [ ] Kemas kini keadaan-watak.md — bila status/hubungan watak berubah
- [ ] APPEND validator-adegan-intim.md — setiap adegan intim diluluskan (apa dah dipakai = larangan ulang unit depan)
- [ ] Commit + push ke kedua-dua remote

---

## F. ISU BERULANG (Teguran Pengguna)

### Isu #1: Tulis dulu, baru semak kemudian
**Sebab:** Fokus beralih ke kandungan semasa jana panjang, kesedaran format hilang.
**Fix:** Baca checklist ini SEBELUM mula. Jangan masuk "mode menulis" tanpa "mode pemeriksaan."

### Isu #2: Semak cuma cari apa yang ditegur kali terakhir
**Sebab:** Grep untuk terma spesifik tetapi tak semak SEMUA isu.
**Fix:** Semak SEMUA isu yang diketahui — katalog, label, dinding keempat, POV, watak, bahasa.

### Isu #3: Context drift
**Sebab:** Semasa generate panjang (5K+), konvensyen menipis dalam context window.
**Fix:** Jana per adegan (≤500 patah). Baca semula perenggan terakhir sebelum sambung.

### Isu #4: Tampal fail lama
**Sebab:** Baca fail lama, susun semula, tambah format — teras masih fail lama.
**Fix:** Jana dari awal. Baca fail lama hanya sebagai rujukan alur/nama.

### Isu #5: "SELESAI" dalam memory sebelum fail wujud
**Sebab:** Catat niat sebagai realiti.
**Fix:** Jangan tulis "SELESAI" sehingga `ls`/`wc` mengesahkan fail wujud.

### Isu #6: Perkataan bukan BM Baku
**Sebab:** Data latihan model bercampur (Indonesia + Malaysia).
**Fix:** Tapis setiap perkataan. Jika tak pasti 100% BM Baku, guna alternatif biasa.

### Isu #7: Corak "X yang ada Y"
**Sebab:** Jalan pintas murah untuk konvey subtekstuk dalam POV orang ketiga.
**Fix:** Ganti dengan perihalan fizikal, tindakan, deria, atau struktur ayat yang tunjuk.

### Isu #8: Adegan seks sama/tampal
**Sebab:** Setting & milik watak tidak dibezakan; "bau sabun" diulang semua watak.
**Fix:** Setiap watak & ruang ada ciri deria EKSKLUSIF. Rujuk panduan-deria-ruang.

### Isu #9: Corak "Dua X yang..." berulang
**Sebab:** Struktur ayat berulang menjadi corak mekanikal — "Dua perempuan yang berdiri, dua perempuan yang bagi kereta..."
**Fix:** Variasikan struktur ayat. Tiada corak "Dua X yang..." berulang ≥3 kali per fail.

### Isu #10: Corak "Kuasa dari..." berkatalog
**Sebab:** Senarai panjang dalam struktur berulang — "Kuasa dari kereta, kuasa dari jam, kuasa dari dua perempuan..."
**Fix:** Tulis sebagai naratif ringkas, bukan senarai katalog.

### Isu #11: Templat lapuk kontradiksi
**Sebab:** TEMPLAT-RINGKASAN-ADEGAN guna format lama (dialog italik, fikiran bold) yang kontradiksi konvensyen semasa.
**Fix:** Sentiasa ikut PANDUAN-SEMAKAN §D Lapisan 1, bukan templat lapuk.

---

## G. PROTOKOL SEMAKAN PER FAIL

### G.1 Ringkasan Adegan (Selepas Jana Adegan Seks/Intim)
Setiap adegan seks/intim mesti ada ringkasan dengan medan wajib:
- **POV** + **TAHAP** (penuh/sederhana/berulang kecil)
- **POSISI** (peta anggota) + **PERUBAHAN** (bila/sebab)
- **EMOSI MASUK** (per watak) + **ARC EMOSI** + **KEBUTUHAN EMOSI**
- **PANGGILAN FASA** + **DIALOG INTIM** (≥2 contoh)
- **SELEPAS** (fasa + perilaku + permintaan + tempoh)
- **CEMBURU** (ya/tidak, siapa, jenis, pencetus, keluar sebagai, kesan skor)
- **AYUNAN** (GAS+X | BREK+Y | Skor→Z)
- **TABU PECAH** (lapisan, sebab, %)
- **KESAN FIZIKAL** (tanda, bau, keadaan pakaian)

### G.2 Semakan Konsistensi Fakta
- Semak nama watak vs fakta-kanon.md
- Semak umur watak vs garis masa
- Semak lokasi vs lokasi.md
- Semak jarak/tempat vs fakta-kanon.md
- Semak timeline vs event-log.md

### G.3 Semakan Format
- Frontmatter `name` + `description` ada?
- Dialog semua ada tanda petik?
- Fikiran semua ada italik?
- Tiada label meta?
- Tiada English dalam naratif?

> **Nota:** Semakan kualiti prose ada di §D Lapisan 1 (14 item). G.4 dibuang kerana duplikasi.

---

*Fail ini ialah protokol semakan tunggal.*
