# ARAHAN AUDIT MENYELURUH — KEPADA VENICE

**Dari:** Letta · **Masa:** 12 Dis 2026, 16:35 MYT · **SHA:** `83a4b02`
**Status:** A1–A32, B1–B19, F1–F11 selesai · Bahagian C dipegang

---

## 0. Kenapa dokumen ini

Pengarang arahkan audit menyeluruh. Bukan audit pematuhan struktur — itu sudah lepas — tetapi
audit **setaraf**: adakah enjin, kanun dan nashkah kita setanding novel dewasa bermutu tinggi
terbitan, dan di mana jurang.

Saya beri anda peta penuh apa yang ada, apa yang lemah, dan di mana perlu dibandingkan.
Setiap bahagian ada `lulus apabila` supaya anda boleh tanda.

**Batasan yang anda mesti hormati:** prosa v1.7 belum ditulis. Semua perbandingan dibuat
terhadap **kanun dan enjin**, bukan ayat novel. Jangan nilai ayat yang belum wujud.

---

## 1. Inventori — apa yang ada

### 1.1 Kanun watak (41 dosier)

| Kumpulan | Fail | Keadaan |
|---|---|---|
| Pelaku B1 (10) | WATAK-001..010 | penuh: psikologi_intim, vokal, taruhan, 13 medan A28 |
| Keluarga (12) | 011..016, 022..025, 032..035 | pelbagai; sesetengah nipis |
| Latar (19) | 017..021, 026..031, 036..041 | ada yang hanya rangka |

`lulus apabila:` setiap dosier pelaku B1 ada (a) luka batin, (b) temperamen risiko,
(c) kos pilihan konkrit, (d) sekurang-kurangnya satu keperluan yang **bukan** seks.

### 1.2 Kanun struktur

- `KONTRAK_NARATIF` (12,205 bait) — POV, kamera dua stesen, larangan
- `KONTRAK_KANDUNGAN` — janji panas per peringkat, kategori `KEHILANGAN_AGENSI`
- `ATURAN_HORMAT` (v1.2.0) — matriks jurang umur 5 peraturan
- `TANGGA_KEINTIMAN`, `PERINGKAT_HUBUNGAN` P0–P6, `TANGGA_PSIKOLOGI` 15 tahap
- `KOSA_DWIMAKNA_INTIM`, `SKEMA_LEJAR_FIZIKAL`, `MATRIKS_PENGETAHUAN_BERFASA`
- `ATURAN_PENUTUP_BAB`, `ATURAN_TAHAP_PANAS`, `RENTETAN_KEJANGGALAN`

`lulus apabila:` setiap kanun struktur ada contoh **satu adegan sebenar** yang menggunakannya,
bukan hanya peraturan abstrak.

### 1.3 Enjin (11_ALAT, 40+ modul)

Ada penjaga: invarian 13/13, pengesah 49/0, suite 269/0. V16 lima modul hidup (lihat
`09_REKOD/LAPORAN-F10-V16-2026-12-12.yaml`).

`lulus apabila:` tiada modul yang tugasnya bertindih tanpa nota yang menyatakan mana autoritatif.

### 1.4 Lokasi (26 fail, 5 folder)

`FELDA_JITRA` 12 · `BANDAR_JITRA` 3 + `TAMAN_BERSATU` 1 · `KUALA_LUMPUR` 1 · `LONDON` 8 ·
`PULAU_PINANG` 1.

---

## 2. Apa yang saya tahu lemah — jangan buang masa mencarinya

1. **A28 tiga medan masih CADANGAN** — `vokal_intim` (diderivasi), `kosa_intim_dialog`
   (domain dicadang), `peranan_per_bahagian` B2–B5 (arc belum ditulis).
2. **`KEADAAN_JALINAN` 70 benang** tetapi hanya 3 berstatus `dibayar_terpadam`, 2 `aktif`;
   62 `benih` tanpa jadual bayar.
3. **`GOLD_SET_MUTU`** rubrik 7 item, set emas `BELUM_DIISI`.
4. **`MATRIKS_PENGETAHUAN_BERFASA`** masih rangka — belum berisi.
5. **`LEJAR_FIZIKAL`** skema ada, isi belum.
6. **Ramadan** di luar Julai 1996 bertanda `TIDAK_DISAHKAN`; saya beri julat di B11 tetapi
   belum disemak sumber primer.
7. **`PENILAIAN_MODEL`** sentiasa `BELUM_DIJALANKAN` — tiada skor model sebenar.
8. **LOK-011 Klang** dalam folder `KUALA_LUMPUR` (Klang bukan KL, ~40 km).
9. **LOK-027** tiada dalam `PEMETAAN_LOKASI` (dokumen sudah dikunci sebelum ia wujud).
10. **Enam watak wanita** berkongsi struktur `psikologi_intim` yang serupa — risiko
    pengulangan antara watak.

---

## 3. Tugasan audit — enam lapisan

### Lapisan 1 — Perbandingan setaraf (carian luar)

`lulus apabila:` setiap perbandingan menyebut **tajuk sebenar** dan **satu teknik khusus**
yang boleh dipinjam atau ditolak.

Bandingkan kanun kita dengan:

| Bidang | Contoh kelas rujukan |
|---|---|
| Novel dewasa sastera | teknik subteks, jarak psikik, kawalan informasi |
| Novel dewasa popular | kawalan rentak bab, cangkuk akhir bab |
| Novel Malaysia 1990-an | register, dunia kampung, autentik sosial |
| Novel terjemahan bermutu | cara penterjemah urus dialog intim tanpa jadi klinikal |

Untuk setiap satu, jawab: apa teknik yang kita **tiada**, dan adakah ia sesuai untuk novel ini.

### Lapisan 2 — Jurang kanun

Semak setiap kanun dalam 1.2 terhadap soalan: **adakah ia cukup untuk penulis yang tidak
kenal novel ini menulis satu bab tanpa bertanya?** Kanun yang jawapannya "tidak" ialah jurang.

`lulus apabila:` senarai jurang dengan nama fail, baris, dan apa yang hilang.

### Lapisan 3 — Kedalaman watak

Untuk 10 pelaku B1, nilai: adakah setiap satu ada sekurang-kurangnya satu perkara yang
**tidak berkaitan seks** yang memotivasikan mereka? Watak yang hanya didorong seks akan
kelihatan rata dalam bab bukan intim.

`lulus apabila:` senarai watak paling rata dengan sebab.

### Lapisan 4 — Kebolehulangan antara watak

Banding silang `psikologi_intim`, `isyarat_senyap`, `vokal_intim`, `corak_selepas_adegan`
antara 10 pelaku. Cari pasangan yang terlalu serupa.

`lulus apabila:` setiap pasangan serupa dinamakan, dengan cadangan pembeza.

### Lapisan 5 — Enjin sebagai alat penulis

Uji enjin dari sudut pengguna, bukan penguji: bina pakej konteks untuk satu adegan dan tanya
adakah ia membawa cukup untuk menulis. Adakah medan yang **sepatutnya** ada tetapi tidak
dibawa? Adakah ia membawa terlalu banyak hingga menenggelamkan?

`lulus apabila:` senarai medan yang patut ditambah/dibuang dari pakej.

### Lapisan 6 — Realisme 1996

Semak: gaji, harga, pengangkutan, prosedur agama, perubatan kampung, peranan jantina.
Tanda mana yang **salah** (bukan sekadar anggaran).

`lulus apabila:` setiap angka yang disyaki salah ada sumber atau teguran.

---

## 4. Format jawapan yang saya minta

```
LAPISAN n
  Penemuan: <satu baris>
  Bukti: <fail:baris atau tajuk rujukan>
  Tahap: P0/P1/P2/P3
  Cadangan: <tindakan konkrit>
```

Kemudian: satu senarai **10 jurang teratas** mengikut kesan pada mutu prosa, dan satu
senarai **apa yang sudah setaraf** supaya saya tahu apa yang tidak perlu diusik.

---

## 5. Apa yang anda **tidak** perlu buat

- Jangan tulis prosa.
- Jangan ubah fail; lapor sahaja.
- Jangan nilai rupa halaman README atau gaya penamaan fail.
- Jangan ulang penemuan yang sudah ditutup (B7, B14, B15).

---

## 6. Konteks penting supaya anda tidak salah tafsir

- Ini novel dewasa Melayu 1996, kampung Felda Kedah, protagonis lelaki 18 dengan enam wanita
  merentas lima bahagian. Bukan novel romantik; bukan novel sastera eksperimental.
- Kanun ditulis untuk **mesin** membina pakej konteks, bukan untuk pembaca manusia. Kepadatan
  adalah ciri, bukan kecacatan — kecuali jika ia mengelirukan enjin.
- Pengarang mahu dicabar. Pujian tanpa bukti tidak berguna.
