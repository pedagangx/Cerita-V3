---
name: templat-konteks-unit
description: Templat standard untuk blok Konteks Unit — musim, waktu, suasana, tubuh, ekonomi, lokasi, modifier GAS/BREK. Isi sekali per unit.
---

# Templat Konteks Unit — Segitiga Larangan

> **Tujuan**: Standardkan blok Konteks Unit yang ditambah ke plot ringkas dan plot terperinci.
> **Rujukan**: `AUTHOR-OS.md` §3 (Kernel), `Logs/garis_masa.md`, `02_dinamik/skor-tabu.md`

---

## Keperluan Konteks Unit

Setiap unit cerita (Prolog, Intermission, Bab) mesti ada blok Konteks Unit yang ditetapkan SEKALI di awal, kemudian semua adegan dalam unit itu guna konteks yang sama.

**Formula**: Konteks Unit = [Musim/cuaca] + [Waktu] + [Suasana kampung/bandar] + [Tubuh watak semasa] + [Ekonomi] + [Lokasi] + [Modifier GAS/BREK]

---

## Borang Konteks Unit (Salin untuk guna)

```
## Konteks Unit: [Unit]

### Musim & Cuaca
- **Musim**: [cth: Mac — monsun peralihan]
- **Cuaca harian**: [cth: hujan lebat petang 3-5pm, panas pagi]
- **Kesan pada cerita**: [cth: jalan becek, baju basah, tingkap tutup]

### Waktu
- **Waktu utama adegan**: [cth: malam (lampu minyak), subuh (selepas), Sabtu pagi]
- **Kesan waktu**: [cth: malam = pelindung (seks tersembunyi) + risiko (jiran dengar)]
- **Irama bab**: [cth: tenang = petang/senja; tegang = tengah malam]

### Suasana Kampung/Bandar
- **Suasana**: [cth: sepi selepas Haji Osman, kenduri arwah 40 hari]
- **Sosial**: [cth: jiran perhati, gosip pasar, masjid aktif]
- **Rumah/lokasi berevolusi**: [cth: rumah Nek Odah sepi → hidih selepas Nazri datang]

### Tubuh Watak Semasa
- **[Watak A]**: [umur] — [keadaan tubuh — cth: 18, bahu melebar, kote 6.5"]
- **[Watak B]**: [umur] — [cth: 68, tubuh kering menopause, tangan kerinting]
- **[Watak C]**: [umur] — [cth: 40, tetek mengkal selepas bersalin, bau ikan]

### Ekonomi
- **Tahap**: [cth: miskin-kampung, tiada kereta, jalan kaki/bas]
- **Kesan**: [cth: pakaian lusuh, tiada wangian mahal, kain diulang pakai]
- **Dinamik**: [cth: Nazri miskin sekarang, kaya kemudian (saham London)]

### Lokasi Utama
- **Lokasi 1**: [cth: rumah Nek Odah — bilik tidur, tikar pandan, lampu minyak]
- **Lokasi 2**: [cth: rumah Rozita sebelah — dinding nipis, kipas berdecit]
- **Risiko per lokasi**: [cth: dinding nipis → erangan boleh kedengaran]

### Modifier GAS/BREK
- **GAS asas**: [cth: rendah (awal cerita, ilmu baru diturunkan)]
- **BREK asas**: [cth: tinggi (tabu nenek-cucu, dinding nipis)]
- **Modifier keadaan**: [cth: +ekonomi miskin (BREK+), +malam (GAS+, BREK-)]
- **Trend**: [cth: GAS naik perlahan, BREK turun selepas ilmu diterima]
```

---

## Peraturan

1. **Isi SEKALI per unit** — semua adegan guna konteks yang sama
2. **Garis masa pemacu** — semak `Logs/garis_masa.md` untuk tarikh/musim/waktu
3. **Tubuh semasa** — semak `Watak/watak_dinamik/` untuk keadaan tubuh terkini
4. **Modifier keadaan** — semak `02_dinamik/skor-tabu.md` untuk GAS/BREK asas
5. **Masuk cerita = TUNJUK** — hujan berbunyi, perut nampak, kereta bersinar. Bukan cerita.
6. **Waktu = enjin plot** — malam = pelindung + risiko; siang = bahaya; subuh = selepas
7. **Suasana = watak tidak langsung** — musim, cuaca, sosial sebagai cermin emosi

---

## Contoh Konteks Unit (Prolog I)

```
## Konteks Unit: Prolog I

### Musim & Cuaca
- Musim: Mac 2016 — monsun peralihan
- Cuaca: hujan petang, panas pagi, malam lembap
- Kesan: jalan kampung becek, baju basah bila balik pasar

### Waktu
- Waktu utama: malam (lampu minyak), subuh (selepas), Sabtu pagi (Halimah)
- Kesan: malam = keintiman + risiko (jiran dengar)
- Irama: tenang-sensual (malam), jujur (subuh)

### Suasana Kampung
- Suasana: sepi selepas Haji Osman, Nek Odah tinggal sorang
- Sosial: jiran perhati, gosip pasar
- Rumah: sepi → hidih selepas Nazri datang

### Tubuh Watak Semasa
- Nazri: 18 — bahu melebar, kote 6.5", jantan muda
- Nek Odah: 68 — menopause kering, tangan kerinting
- Rozita: 40 — tetek mengkal, bau ikan/sisik
- Halimah: 48 — menopause lambat, tangan kasar

### Ekonomi
- Tahap: miskin-kampung, jalan kaki/bas, tiada kereta
- Kesan: kain lusuh, bedak biasa, tiada wangian mahal

### Lokasi Utama
- Rumah Nek Odah: bilik tidur, tikar pandan, lampu minyak, rak botol
- Rumah Rozita sebelah: dinding nipis, kipas berdecit, TV
- Risiko: dinding nipis → erangan boleh kedengaran

### Modifier GAS/BREK
- GAS asas: rendah (ilmu baru diturunkan, keintiman awal)
- BREK asas: tinggi (tabu nenek-cucu, dinding nipis, jiran)
- Modifier: +malam (GAS+, BREK-), +miskin (BREK+)
- Trend: GAS naik perlahan, BREK turun selepas ilmu diterima
```

---

*Dirujuk oleh: `AUTHOR-OS.md` §3, `templat-plot-ringkas.md`, `templat-plot-terperinci.md`*
