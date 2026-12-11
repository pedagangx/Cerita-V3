---
name: templat-dinamik-watak
description: Templat standard untuk fail dinamik per watak di Watak/watak_dinamik/. Track perubahan umur, status, hubungan, tubuh, skor sepanjang cerita.
---

# Templat Dinamik Watak — Segitiga Larangan

> **Tujuan**: Standardkan fail dinamik per watak. Setiap watak ada fail sendiri di `Watak/watak_dinamik/`.
> **Rujukan**: `AUTHOR-OS.md` §7.7, `02_dinamik/keadaan-watak.md`, `02_dinamik/skor-tabu.md`

---

## Borang Dinamik Watak (Salin untuk guna)

```
---
description: Fail dinamik [Nama] — perubahan umur, status, hubungan, dan skor sepanjang cerita
---

# WATAK DINAMIK — [Nama]

> **Umur statik (Prolog I)**: [Umur] tahun
> **Umur terkini ([Unit terkini])**: [Umur] tahun
> **Fail rujukan statik**: `watak.md` §[N]

---

## LINJAKAN MASA

### Prolog I–V (Umur [XX], [tempoh])
- [Peristiwa/ perubahan utama]
- [Peristiwa/perubahan]

### Intermission 1–4 (Umur [XX]→[XX], [tempoh])
- [Peristiwa/perubahan]

### Intermission 5–8 (Umur [XX], [tempoh])
- [Peristiwa/perubahan]

### Intermission 9–14 (Umur [XX]→[XX], [tempoh])
- [Peristiwa/perubahan]

### Intermission 15 (Umur [XX]→[XX], [tempoh])
- [Peristiwa/perubahan]

### Bab 01 (Umur [XX], [tempoh])
- [Peristiwa/perubahan]

---

## PERUBAHAN TUBUH SEPANJANG MASA

### Prolog I ([Umur])
- [Keadaan tubuh — cth: tetek pejal, bahu melebar]

### Intermission [XX] ([Umur])
- [Perubahan — cth: mengandung 3 bulan, perut mula bengkak]

### Bab 01 ([Umur])
- [Perubahan — cth: pasca-bersalin, tubuh berubah]

---

## PERUBAHAN HUBUNGAN

| Unit | Watak | Perubahan | Tahap |
|------|-------|----------|-------|
| [Unit] | [Nama] | [cth: kenalan → keintiman] | [skor] |

---

## PERUBAHAN STATUS

| Unit | Status | Nota |
|------|--------|------|
| [Unit] | [cth: Bujang → Mengandung] | [detail] |

---

## SKOR PENERIMAAN (RINGKAS)
> Detail penuh di `02_dinamik/skor-tabu.md`. Bahagian ini ringkasan sahaja.

| Unit | Skor | Fasa | GAS | BREK | Peristiwa |
|------|------|------|-----|------|-----------|
| [Unit] | [N] | [Fasa] | [N] | [N] | [pencetus] |
```

---

## Peraturan

1. **Satu fail per watak** — di `Watak/watak_dinamik/dinamik_[nama].md`
2. **Umur statik di watak.md** — fail dinamik track perubahan sahaja
3. **Skor detail di skor-tabu.md** — fail dinamik ringkasan sahaja, jangan ulang formula
4. **Tubuh dinamik** — umur, mengandung, bersalin, kaya/miskin berubah tubuh
5. **Kemas kini selepas setiap unit diluluskan** — bukan sebelum
6. **Bila semua watak +1 tahun** — kemas kini SEMUA fail dinamik, bukan protagonist sahaja

---

*Dirujuk oleh: `AUTHOR-OS.md` §7.7*
