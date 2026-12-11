---
name: templat-watak
description: Templat standard untuk profil watak Segitiga Larangan. Pastikan semua medan wajib ada dan seragam antara watak.
---

# Templat Watak — Segitiga Larangan

> **Tujuan**: Standardkan profil watak supaya semua medan wajib ada. Gunakan templat ini bila tambah watak baharu ke `watak.md` (utama) atau `watak_sampingan.md` (sampingan).
> **Rujukan**: `AUTHOR-OS.md` §7.7 (Bina Watak Baharu), `09_rujukan/bahasa/cheat-sheet-watak.md`

---

## Borang Watak (Salin untuk guna)

```
## [N]. [Nama] ([Nama Panggilan]) — [Peranan]

**Trigger arahan**: `#[trigger]`

### Maklumat Asas
- **Nama**: [Nama penuh]
- **Pekerjaan**: [Pekerjaan/status]
- **Umur (statik ketika cerita bermula)**: [Umur] tahun
- **Tinggi**: [~XXX cm] — [perbandingan dengan Nazri 172cm]
- **Dialek/Loghat**: [Loghat/negeri]
- **Bangsa**: [Bangsa/etnik]
- **Rambut**: [Ciri rambut]
- **Status**: [Bujang/kahwin/janda/duda]
- **Anak**: [Tiada/nama + umur]
- **Orientasi Seks**: [Heteroseksual/biseksual]

### Fizikal
- **Saiz Tetek**: [Saiz — tanpa nombor, cth "pejal dan berisi", "kendur selepas bersalin"]
- **Saiz Bontot**: [Saiz — cth "penuh", "kencat muda"]
- **Warna Kulit**: [Cth: sawo matang, putih susu, gelap]
- **Bentuk Tubuh**: [Cth: gempal, langsing, tegap]
- **Kote** (jika lelaki): [saiz + ciri]
- **Bibir**: [Cth: penuh, nipis, tebal bawah]
- **Mata**: [Cth: hitam legap, coklat lembut]
- **Hidung**: [Cth: mancung, kecil]
- **Tahi Lalat / Lesung Pipit**: [Cth: tahi lalat leher, lesung pipit bawah bibir — atau "tiada"]
- **Bau Tubuh**: [Cth: lelaki muda + minyak urut, ikan + minyak masak]

### Panggilan
- **Panggilan Naratif**: [Nama dalam naratif]
- **Panggilan Dialog Umum**: [Nama panggilan biasa]
- **Panggilan Dialog dengan Protagonis**: [Cth: "Nazri", "budak tu", "Encik"]
- **Panggilan Intim**: [Cth: "Sayang", "Abang", "Mah berdua"]
- **Panggilan kepada Protagonis**: [Cth: "Rie", "Ayie", "you"]
- **Rujuk Diri**: [Cth: "aku", "saya", "Mah", "I"]

### Intimacy Ladder (Panggilan maju)
| Fasa | Panggilan watak→Nazri | Panggilan Nazri→watak |
|------|----------------------|----------------------|
| Rintang | [cth: "budak tu"] | [cth: "Kak Ita"] |
| Bergelut | [cth: "Rie"] | [cth: "Ita"] |
| Terima | [cth: "Sayang"] | [cth: "Sayang"] |
| Penuh | [cth: "Abang"] | [cth: "Mah berdua"] |

### Latar Belakang
- **Tahap Agama**: [Sederhana/warak/kurang]
- **Latar Belakang Keluarga**: [Ringkas]
- **Personaliti & Gaya**: [Cth: pendiam observatif, terus-terang]
- **GAS (Potensi)**: [Potensi keingunan]
- **GAS (yang membuka)**: [Peristiwa yang buka GAS]
- **BREK (asas)**: [Halangan psikologi/sosial]
- **Tabu**: [Senarai tabu — lihat skor-tabu.md untuk lapisan + kunci pecah]

### Pakaian & Ekonomi
- **Pakaian Harian**: [Cth: baju kurung kapas hijau pudar]
- **Pakaian Intim**: [Cth: baju kelawar lusuh]
- **Pakaian Dalam**: [Jenis + fabrik — cth: bra kapas putih, tiada lace]
- **Aksesori**: [Cth: gelang emas tipis, cincin kahwin, subang]
- **Fabrik**: [Cth: kapas (lusuh, berkedut — miskin)]
- **Ekonomi**: [Miskin-kampung / Sederhana / Kaya-bandar]

### Ilmu (jika ada hubungan dengan ilmu batin)
- **Ilmu Penunduk**: [Ada/tiada — ciri]
- **Ilmu Pemanis**: [Ada/tiada — ciri]
- **Aura Protagonis**: [Ada/tiada — ciri]

### Intim (diisi jika watak dewasa 18+)
- **Bau Khas**: [Bukan "sabun" — specifik: cth "melur + bedak kunyit"]
- **Vokal Semasa Intim**: [Cth: tahan/gigit bibir, erangan kuat, dirty talk English]
- **Aftercare**: [Gegas/tinggal/menangis/pura-pura — cth: "gegas awal (takut suami) → berani tinggal"]
- **Cemburu**: [Jenis: posesif/kompetitif/takut hilang/maruah — pencetus — keluar sebagai]
- **Bilik Khas**: [Cth: tikar pandan + rak botol, kipas berdecit + TV]

### Skor Penerimaan
- **Skor mula**: [Nombor — rujuk `02_dinamik/skor-tabu.md`]
- **Fasa mula**: [Rintang/Bergelut/Terima/Penuh]
- **Tabu lapisan**: [Rujuk skor-tabu.md — jangan ulang di sini]
```

---

## Medan Wajib vs Pilihan

| Medan | Wajib | Pilihan | Nota |
|-------|-------|---------|------|
| Maklumat Asas | ✅ Semua | — | |
| Fizikal | ✅ Semua | Kote (perempuan: "—") | Tahi lalat/lesung pipit: "tiada" jika none |
| Panggilan | ✅ Semua | — | Intimacy Ladder wajib jika watak dewasa |
| Latar Belakang | ✅ Semua | — | |
| Pakaian & Ekonomi | ✅ Semua | — | Pakaian dalam wajib (audit 5 Sep) |
| Ilmu | — | ✅ Jika ada hubungan ilmu | Kosongkan jika tiada |
| Intim | — | ✅ Jika watak dewasa 18+ | Kosongkan jika <18 atau bukan watak intim |
| Skor Penerimaan | ✅ | — | Rujuk skor-tabu.md, jangan ulang detail |

## Peraturan

1. **Umur statik** = umur ketika Prolog I. Perubahan di `Watak/watak_dinamik/` + `keadaan-watak.md`
2. **Tiada nombor saiz** — "36D" dilarang. Guna perihalan organik
3. **Bau specifik** — jangan "sabun". Guna bahan sebenar (melur, kapur, minyak urut)
4. **Watak <18**: Seksyen Intim kosong. Watak kekal di `watak_sampingan.md`
5. **Selepas isi**: kemas kini `cheat-sheet-watak.md`, `skor-tabu.md`, `keadaan-watak.md`, `fakta-kanon.md`

---

*Dirujuk oleh: `AUTHOR-OS.md` §7.7*
