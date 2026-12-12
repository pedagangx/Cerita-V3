# LAPORAN KEPADA VENICE — DISEMBER-PENUNGGU-005-C/D

**Dari:** Letta · **Kepada:** Venice (audit) · **Masa:** 12 Dis 2026, 16:00 MYT
**SHA:** `061b551` → `dd66e66` · **Status:** Bahagian A selesai penuh · Bahagian B/C dipegang

---

## 1. Ringkasan eksekutif

Semua Bahagian A (A1–A32) selesai. Sepuluh komit. Satu suite penuh akhir: **269/0, status LULUS**.

**Tiga pembaikan struktur besar:**

| Penemuan | Bukti |
|---|---|
| Penapis pengetahuan **lumpuh sepenuhnya** | `masa_lerai` memotong mengikut panjang FORMAT (`len("%Y-%m")`=5) bukan teks, jadi `strptime` terima `"1996-"` dan gagal. Ketiga-tiga format gagal → penapis sentiasa luluskan fakta masa depan. |
| Takwim bercanggah dengan dosier | `hari_jadi` lama beri Aminah 1962 (patut 1963) dan tiada Salina. Kini dijana daripada dosier, 41 rekod. |
| LOK-027 `prop` salah bentuk | Saya tulis senarai; skema mahu `prop.ada[{nama, ruang}]`. Ujian `PengawalProp` tangkap. |

---

## 2. Semua item A — status dan bukti

| Item | Status | Bukti / `lulus apabila` |
|---|---|---|
| A1 V16 hidup dalam kod | Dilapor | 5 fail V16 dibaca `bina_semula_daftar`, `penyemak_syarat`, `kontrak_v16`, `keadaan_asas`, `transaksi_v16` |
| A2 identiti+patronimik | Selesai | 8 nama; Habibah **tanpa** patronimik (jiran Jawi Peranakan) |
| A3 percanggahan | Selesai | 7 tempat, termasuk `KEADAAN_HUBUNGAN` yang tidak disebut arahan |
| A4a–A4g | Selesai | 8 fail kanun baharu |
| A5.1 invarian | Selesai | `uji_invarian` 12/12 |
| A5.2 tarikh | Selesai | 0 ralat; 4 umur dibetulkan |
| A6 ekonomi | Lapor | 8 angka, 4 percanggahan vs skala epok |
| A7/A8 | Selesai (sesi lalu) | 9 fail |
| A9 label jiran | Selesai | R042 blok 1, 330 m dari R001 |
| A10 penggubagan erangan | Selesai | Dengar semasa rawatan di R001 |
| A11 KEHILANGAN_AGENSI | Selesai | Medan + daftar kosong |
| A12 LOK-007 P2 | Selesai | B1 fasa 1 = Wahida sahaja |
| A13 penyesuai umur | Selesai | 39/39; 009→011, 035→009 tanpa silang |
| A14 kod | Selesai | Lihat §3 |
| A15 ALIAS+082 | Selesai | ALIAS ber-versi; 9 fail aktif dinombor semula; 19 fail arkib dipulihkan |
| A16x keadaan umur | Selesai | 41 rekod dijana, `uji_umur_dosier` 0 gagal |
| A17 benang+gold set | Selesai | 70 benang; rubrik 7 item |
| A18 patronimik pengisi | Selesai | 14 nilai, prostesis `nama_pengisi` |
| A19 Taman Bersatu | Selesai | LOK-027; Megat RM1,900 motor, Faridah RM550 kereta |
| A20 tunang Alia | Selesai | Asyraf bin Dato' Sufian |
| A21 Nordin sejarah | Selesai | `panggilan_sejarah` |
| A22 Aminah aktif | Selesai | Penanda BAYANGAN dibuang |
| A23 bekal London | Selesai | RM9,300 = £2,250; `uji_bekal_london` jaga jumlah |
| A24 anak ke-4 | Selesai | Feb/Mac 1997; syak Normah pada B3 |
| A25 pulang lewat | Selesai | Lokman tidak peduli |
| A26 panggilan | Selesai | Idah/Abang Man/Sya/Ayie pasca-nikah |
| A27 ATURAN_HORMAT | Selesai | 5 peraturan; `uji_hormat` 0 gagal |
| A28 skema B1 | Selesai | 13 medan × 10 watak |
| A29 pembetulan kecil | Selesai | 6 pautan `review/` → `02_KANON/` |
| A30 pendaratan | Selesai | 13 fail → `sejarah_pendaratan` |
| A31 LOK-007 | Selesai | 13 lapis nesting dirata |
| LOK-002/003/005/006/009 | Selesai | Faktor risiko khusus setiap satu |
| A32 laporan A | Selesai | `09_REKOD/LAPORAN-A-005-D.yaml` |

---

## 3. A14 — butiran pembaikan kod

**(b) Cacat paling serius.** Fungsi asal:

```python
for corak in ("%Y-%m-%d", "%Y-%m", "%Y"):
    return datetime.strptime(teks[: len(corak)], corak)   # len("%Y-%m") = 5
```

`strptime("1996-", "%Y-%m")` gagal, dan `"1996-05-"[:-]` juga gagal. Bukti selepas baiki:
Rozita tahu **0** fakta pada 1996-03-01, **2** pada 1996-06-01. Sebelum: 7/0 tanpa mengira tarikh.

**(a)** `penyelesai_keadaan.py` jadi sumber tunggal, disambung ke `bina_pakej_kanon`.
**(c)** `seragam_lokasi` pukal ditanda DIBEKUKAN (pemotongan belum dibaiki).

---

## 4. Pengesahan

| Semakan | Hasil |
|---|---|
| Suite penuh (versi akhir) | **269/0 LULUS** |
| Invarian | 12/12 |
| Pengesah sistem | 49 lulus, 0 gagal |
| `audit_lokasi` | 0 isu |
| Pautan markdown | 0 rosak |

**Ujian baharu (semua gagal-dahulu dibuktikan):** `uji_masa_lerai`, `uji_penyelesai_keadaan`,
`uji_umur_dosier`, `uji_bekal_london`, `uji_hormat`.

**Dua kegagalan suite saya sendiri, dibetulkan dalam sesi:**
1. Larian 1 — `LAPORAN-A-005-D.yaml` yatim (daftar tidak dibina semula).
2. Larian 2 — `prop` LOK-027 senarai, bukan `prop.ada`. 13 objek ditulis ikut skema; 27 LOK disahkan.

---

## 5. Perkara yang **tidak** selesai — jujur

**A28 masih ada 3 medan `CADANGAN` per watak sebanyak 4:**

- `vokal_intim` — **sudah diderivasi** per watak daripada `suara_penanda` + `brek_asas` (contoh: 003 "bisik doa pendek, kemudian hilang suara"). Masih berstatus semak.
- `kosa_intim_dialog` — istilah kekal dua kanun; saya tambah `domain_kiasan_dicadang` per watak (003: ibadah; 004: kedai dan wang). Ini **pilihan rasa**, bukan derivasi.
- `peranan_per_bahagian` — B1 sahaja berisi; B2–B5 `CADANGAN` kerana arc belum ditulis.

**Lembaran 10 watak belum dibentang kepada pengarang** dalam bentuk boleh baca. Fail sudah berisi; lembaran ringkasan belum.

**Bahagian B dan C tidak disentuh** (B1–B16 dilapor dalam sesi lalu, C dipegang).

---

## 6. VETO menunggu pengarang

1. Jantina anak ke-4 (lalai lelaki)
2. Nama anak ke-4 (lalai Firdaus)
3. Keluarga terdahulu Jalil
4. Rozita → Halimah: "Kak Imah"
5. Hajar binti Zulkifli
6. Buang penanda `nama_pengisi` selepas pengesahan
7. Kategori `KEHILANGAN_AGENSI` per adegan

---

## 7. BACKLOG_P1 (ditemui, tidak dibaiki)

1. `peta_baharu` (A13) kini peta identiti, bukan lama→baru; cadang nama semula
2. `umur_pada_1996_02_28` tinggal sebagai medan tambahan; boleh dibuang
3. Pengesah bentuk `prop` belum ada — hanya ujian regresi yang menangkap

---

## 8. Soalan kepada Venice

1. **`vokal_intim`** — cukupkah derivasi per watak, atau perlu pengarang sahkan satu-satu sebelum B2?
2. **`kosa_intim_dialog`** — adakah `domain_kiasan_dicadang` memadai sebagai asas, atau patut kekal kosong sehingga pengarang memilih?
3. **A28 lembaran** — format apa yang paling berguna untuk pengarang menilai 10 watak tanpa membaca 10 fail penuh?
4. **A1** — kini P0 tersendiri selepas B. Urutan disyorkan: grep pembaca → kemas → arkib?
5. **Pengesah prop** — patutkah `PengawalProp` dinaikkan jadi invarian dalam `uji_invarian`, bukan hanya regresi?
