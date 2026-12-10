---
name: templat-dialek
description: Templat standard untuk fail dialek baharu di 09_rujukan/bahasa/. Pastikan semua seksyen dialek hadir.
---

# Templat Dialek — Segitiga Larangan

> **Tujuan**: Standardkan fail dialek bila watak baharu dari negeri/wilayah baharu diperkenalkan.
> **Rujukan**: `AUTHOR-OS.md` §7.7, `09_rujukan/bahasa/prinsip.md`, `09_rujukan/bahasa/MASTER-malaysia-language-bible.md`

---

## Keperluan Templat Dialek

Bila watak baharu diperkenalkan dan asalnya disebut (cth. Terengganu, Perak, Sabah):
1. SEMAK fail dialek sedia ada di `09_rujukan/bahasa/` — ada ke fail untuk negeri itu?
2. JIKA TIADA: jana fail dialek baharu guna templat ini
3. Kemas kini `cheat-sheet-watak.md` dengan dialek watak baharu
4. Jangan biarkan watak "tiada dialek" — jana dahulu sebelum menulis dialog

---

## Borang Dialek (Salin untuk guna)

```
---
name: dialek-[negeri]
description: Dialek [Negeri] — kata ganti, partikel, kolokial, register emosi, contoh ayat.
---

# Dialek [Negeri/Wilayah]

> **Pendekatan**: Dialek ditunjukkan melalui leksikal & sintaksis (kata sebenar + struktur ayat), bukan rombak ejaan.
> **Peraturan ejaan**: TIADA rombak fonetik mekanikal (r→q, l→i, dll). Ejaan kata dasar kekal standard.

---

## 1. Kata Ganti Nama

| Standard | [Negeri] | Nota |
|----------|---------|------|
| Saya | [cth: hang] | [konteks: biasa/hormat] |
| Awak | [cth: hang] | |
| Kamu | [cth: demo] | |
| Dia | [cth: dia] | |
| Kita | [cth: kita] | |
| Kami | [cth: kami] | |

## 2. Partikel

| Partikel | Fungsi | Contoh |
|---------|--------|--------|
| [-lah] | [penekanan] | [contoh ayat] |
| [-loh] | [...] | [contoh] |
| [-mah] | [...] | [contoh] |
| [lain-lain] | [...] | [contoh] |

## 3. Kolokial / Kata Sebenar

| Standard | [Negeri] | Makna |
|----------|---------|------|
| [cth: pergi] | [cth: pi] | pergi |
| [cth: duduk] | [cth: dok] | duduk |
| [cth: makan] | [cth: mkn] | makan |
| [...] | [...] | [...] |

## 4. Register Emosi

| Emosi | Gaya | Contoh |
|-------|------|--------|
| Marah | [cth: pendek, tegas] | [contoh ayat] |
| Sedih | [cth: lembut, elengan] | [contoh] |
| Gembira | [cth: cepat, partikel +lah] | [contoh] |
| Ghairah | [cth: ...] | [contoh] |
| Hormat (muda→tua) | [cth: "saya", kata sopan] | [contoh] |
| Sebaya/dekat | [cth: "aku", "hang"] | [contoh] |

## 5. Contoh Ayat

**Biasa**: "[ayat dalam dialek]"
**Hormat**: "[ayat]"
**Marah**: "[ayat]"
**Sedih**: "[ayat]"
**Gurau**: "[ayat]"

## 6. Bandingan dengan Dialek Lain

| Aspek | [Negeri ini] | Kedah | Penang | Manglish |
|-------|-------------|-------|--------|---------|
| Kata ganti | [...] | hang | hang | you |
| Partikel | [...] | -lah/-loh | -lah | -lah |
| Ciri unik | [...] | [...] | [...] | [...] |

## 7. Watak yang Guna Dialek Ini

- **[Nama Watak]** ([umur], [peranan]) — [catatan khas idiolect]
```

---

## Peraturan

1. **Dialek melalui leksikal, bukan ejaan** — jangan rombak ejaan kata dasar
2. **Idiolect per watak** — setiap watak bunyi berbeza (umur, asal, bahasa)
3. **Register ikut konteks** — keluarga kuat, formal lemah
4. **Bahasa hormat** — muda→tua guna kata sopan ("saya", "Nek", "Mak")
5. **Jika ragu** — minta input pengguna, jangan teka
6. **Sumber**: `09_rujukan/bahasa/prinsip.md` (peraturan teras), `MASTER-malaysia-language-bible.md` (sumber penuh)

---

## Fail Dialek Sedia Ada

| Fail | Negeri | Watak |
|------|--------|-------|
| `kedah.md` | Kedah/Utara | Nek Odah, Rozita, Lokman, Halimah, Naimah, Nazri (kampung) |
| `penang-peranakan.md` | Penang Jawi Peranakan | Habibah |
| `manglish-urban.md` | London/English | Nazri (London), Maggie, Sophia, Claris, Natalie |

---

*Dirujuk oleh: `AUTHOR-OS.md` §7.7*
