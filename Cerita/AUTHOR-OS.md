---
name: author-os
description: Pintu masuk tunggal. Boot, laluan, lifecyle adegan dan semakan. Baca setiap sesi.
---

# AUTHOR-OS — *Segitiga Larangan*

> **Fail ini satu-satunya pintu masuk.** Setiap tugas bermula di sini.
> Enjin: `../NOVEL_AUTHOR_OS_v1.7/`. Peraturan prosa: `AGENTS.md`.
> Generasi lama (v1.5/v1.6, Prolog/Intermission, pemicu `#j`/`#k`) sudah diarkib.

---

## 1. BOOT

```
1. AUTHOR-OS.md (fail ini)
2. ../NOVEL_AUTHOR_OS_v1.7/STATUS_PELAKSANAAN.md
3. ../NOVEL_AUTHOR_OS_v1.7/05_KEADAAN/JAM_INDUK.yaml
4. ../NOVEL_AUTHOR_OS_v1.7/01_PROJEK/KEPUTUSAN_PENGARANG.yaml
5. ../NOVEL_AUTHOR_OS_v1.7/05_KEADAAN/ASAS_KEADAAN.yaml
6. ../NOVEL_AUTHOR_OS_v1.7/00_KAWALAN/INDEKS_PENCETUS.yaml (laluan yang ada)
```

Jangan baca `02_dinamik/`, `11_Draft/` atau `13_Archives/` untuk penjanaan baharu. Arkib dibaca hanya bila pengarang menyebutnya.

---

## 2. LALUAN

Enjin menggunakan laluan bernama, bukan pemicu pendek. Senarai penuh 66 laluan: `../NOVEL_AUTHOR_OS_v1.7/00_KAWALAN/INDEKS_PENCETUS.yaml`.

```
python sistem_pengarang.py laluan /plot.ringkas
python sistem_pengarang.py laluan /plot.butiran
python sistem_pengarang.py laluan /adegan.rancangan
python sistem_pengarang.py laluan /adegan.prosa
python sistem_pengarang.py laluan /adegan.keintiman
python sistem_pengarang.py konteks <permintaan.yaml>
```

`plot.ringkas` → `plot.butiran` → `adegan.rancangan` → `adegan.prosa` → `penyuntingan`. Jangan lompat.

Setiap laluan menyatakan sumber yang dimuatkan, syarat dan destinasi artifak. Jika enjin cetak AMARAN, semak sebelum menulis.

---

## 3. KANUN YANG WAJIB DIPATUHI

| Sumber | Isi |
|---|---|
| `02_KANON/PANDUAN_WATAK/` | Dosier watak — nama, tarikh lahir, suara, tubuh |
| `02_KANON/PANDUAN_LOKASI/` | Lokasi — pelan, prop, risiko intim |
| `01_PROJEK/KONTRAK_NARATIF.yaml` | Kamera, POV, kala, tema |
| `03_GAYA/` | Laras, irama, batas adegan intim |

Umur diterbitkan daripada `kelahiran_tarikh` dosier dan masa adegan. Jangan teka.

Lokasi dirujuk dengan nama, bukan kod `LOK-xxx`.

---

## 4. HAD ADEGAN

Sasaran prosa 680 patah perkataan. Had keras 800 patah termasuk metadata. Pecahkan adegan panjang di sempadan detik cerita dan bawa kapsul sambungan.

Jangan minta semua `fokus` serentak — siling pakej 120,000 aksara dan permintaan penuh menggugurkan fail teras.

---

## 5. GELUNG KOREKSI

Bila pengarang menolak atau mengoreksi:

1. Hentikan penjanaan.
2. Rekod koreksi dalam `KEPUTUSAN_PENGARANG.yaml` (tambah, jangan tulis semula).
3. Jika koreksi ialah fakta kanun yang salah, betulkan fail sumber dahulu.
4. Baru sambung.

---

## 6. SEMAKAN

Selepas setiap segmen:

```
python sistem_pengarang.py audit
python sistem_pengarang.py uji
```

Semakan bahasa mekanikal: `../NOVEL_AUTHOR_OS_v1.7/03_GAYA/PENCEGAHAN_KLISE_DAN_PENGULANGAN.yaml`. Grep `yang ada` dalam prosa.

---

## 7. KELULUSAN DAN PENGUNCIAN

| Langkah | Laluan |
|---|---|
| Serah untuk semakan | `ubah-status-artifak` → `10_DALAM_SEMAKAN` |
| Lulus dan kunci | `/luluskan` kemudian `/kunci` |
| Buka semula | `ubah-status-artifak` → `00_DRAF_BELUM_DILULUSKAN` |

`/luluskan` memerlukan rekod kelulusan manusia dan laporan pengesah terikat kepada cincangan versi semasa.

---

## 8. ZON ARTIFAK

| Zon | Kegunaan |
|---|---|
| `00_DRAF_BELUM_DILULUSKAN` | Hasil baharu |
| `10_DALAM_SEMAKAN` | Menunggu keputusan |
| `20_DILULUSKAN_DAN_DIKUNCI` | Terkunci — sah sebagai sumber |
| `30_DIGANTI_ATAU_DITAMATKAN` | Sejarah |
| `90_SIMPANAN_KHAS_PENGGUNA` | Hanya dengan `/arkib.buka` dan id dokumen |

---

## 9. JANGAN

1. Jangan campur sistem lama (Prolog/Intermission, `#j`, pemicu pendek) dalam tugasan baharu.
2. Jangan tulis umur secara manual — terbitkan daripada tarikh lahir.
3. Jangan guna kod `LOK-` dalam prosa.
4. Jangan bocorkan arc masa depan.
5. Jangan minta semua fokus serentak.
6. Jangan banjirkan sembang dengan kandungan penuh.
