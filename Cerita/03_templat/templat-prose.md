---
name: templat-prose
description: Templat standard untuk prose (Fasa D) Segitiga Larangan. Format penerbitan; panjang bab minima 3,200 (keras) / tengah 4,000 / melebihi 5,000 dibenarkan bila adegan menuntut perincian.
---

# Templat Prose (Fasa D) — Segitiga Larangan

> **Tujuan**: Standardkan format prose. Pastikan format penerbitan, panjang bab minima 3,200 (keras) / tengah 4,000 / melebihi 5,000 dibenarkan bila adegan menuntut perincian, tiada label/katalog.
> **Rujukan**: `AUTHOR-OS.md` §7.4, `09_rujukan/anchor-style.md`, `09_rujukan/negative-examples.md`

---

## Borang Prose (Salin untuk guna)

```
---
name: "[unit]-[tajuk]"
description: [Satu ayat ringkas]
---

# [Unit]: [Tajuk Kecil]

[Prose bermula di sini — naratif mengalir, adegan demi adegan]

***

[Penanda pemisah adegan — guna *** atau biarkan mengalir]

[Prose adegan seterusnya]
```

---

## Format Penerbitan (WAJIB)

| Elemen | Format | Dilarang |
|--------|--------|----------|
| Dialog | Tanda petik `"..."` | ~~Italik dialog~~ |
| Fikiran dalaman | Italik `*...*` (tanpa petik) | ~~Label "Fikiran X:"~~ |
| Naratif | Biasa (tiada format) | ~~English dalam naratif~~ |
| Pemisah adegan | `***` atau mengalir | ~~Heading bernombor~~ |
| POV | Satu per adegan | ~~Head-hopping~~ |

## Fikiran Dalaman Per Watak

| Watak | Bahasa Fikiran | Format |
|-------|---------------|--------|
| Nazri | BM Baku | Italik `*...*` |
| Semua watak Melayu | BM Baku | Italik `*...*` |
| Sophia & Maggie | English | Italik `*...*` |
| Lain-lain London | English (jika native) / BM (jika Melayu) | Italik `*...*` |

## Peraturan Prose

1. **Panjang bab: minima 3,200 (keras) / had tengah 4,000 / melebihi 5,000 dibenarkan bila adegan menuntut perincian** (ketetapan pengarang 28–30 Nov 2026)
2. **Jana per adegan/segmen, ≤800 patah per output** — semak selepas setiap adegan
3. **BM Baku 100%** — tapis setiap perkataan
4. **Show, don't tell** — emosi melalui tindakan/deria, bukan label
5. **Tiada label dalam naratif** — ~~"Aftercare:"~~, ~~"Minggu pertama:"~~, ~~"Pusing 1:"~~
6. **Tiada katalog berangka** — ~~"Pertama:/Kedua:/Ketiga:"~~, ~~"Titik 1/2/3"~~
7. **Tiada "X yang ada Y"** — ~~"senyum yang ada 'jangan tanya'"~~
8. **Tiada kilas balik** — naratif maju ke hadapan sahaja
9. **Tiada blok psikologi** — tunjuk melalui tindakan/deria/fikiran italik
10. **Tiada ukuran berangka** — ~~"36C"~~ → "tetek yang pejal"
11. **Tiada rujukan struktur dari dalam naratif** — ~~"Di Intermission II..."~~
12. **Tiada watak masa depan** — hanya watak yang sudah diperkenalkan
13. **Dialek ikut cheat-sheet** — `09_rujukan/bahasa/cheat-sheet-watak.md`
14. **Bahasa hormat** — muda→tua guna "saya"/"Nek"/"Mak"
15. **Aftercare ditenun** — jangan label, tenun ke naratif
16. **Deria ≥2-3** per titik penting — jalinkan sebagai prosa, bukan senarai

## Semakan Wajib Selepas Setiap Adegan

```
- [ ] ≤500 patah per output?
- [ ] BM Baku 100%? (tapis: keram→sejuk, cubu→cuba, tetelak→tetek, admit→mengaku)
- [ ] grep "yang ada" — ≤2-3 kes semula jadi?
- [ ] Tiada katalog/label/berangka?
- [ ] Tiada English dalam naratif? (grep: gym, suit, sweater, shopping, girlfriend)
- [ ] Dialog petik? Fikiran italik?
- [ ] Dialek ikut cheat-sheet?
- [ ] POV satu per adegan?
- [ ] Tiada kilas balik?
- [ ] Tiada blok psikologi watak?
```

## Semakan Wajib Selepas Fail Penuh

```
- [ ] ≥3,200 patah (had tengah 4,000; melebihi 5,000 dibenarkan bila perincian menuntut)?
- [ ] Nama watak konsisten? (semak ejaan)
- [ ] Alur konsisten dengan plot?
- [ ] Tiada template/checklist/nota tertinggal?
- [ ] Tiada label meta dalam naratif?
- [ ] Tiada ukuran berangka?
- [ ] Tiada "Bayangan pertama/kedua"?
```

---

*Dirujuk oleh: `AUTHOR-OS.md` §7.4*
