# Segitiga Larangan — Pakej Penuh v1.6.2

## Kandungan
- `NOVEL_AUTHOR_OS_v1.6/` — ENJIN v1.6.0-rc2 (265 ujian, 49 audit) + KANUN (02_KANON) + KEADAAN (05_KEADAAN) + ARTIFAK (07_ARTIFAK) + KAWALAN (00_KAWALAN)
- `Cerita/` — bible cerita, PLOT (review/Bab_09_Plot.md), PROSA DIKUNCI Bab 01-08 (00_cerita/), KANON_SIGNATURE_SEKS_WATAK.md, semua dokumen review
- `pelayan_kunci_pengarang.py` — borang web tandatangan pengarang (port 8791)
- `kunci_pengarang.bin` — kunci peribadi pengarang (IDENTITI: PENGARANG-435fae9e) — WAJIB dijaga
- `NOVEL_AUTHOR_OS_v1.6/09_REKOD/LAPORAN_PELAKSANAAN/` — semua spesifikasi, kelulusan bertandatangan, laporan

## Keadaan semasa (6 Dis 2026)
- Fasa: PENGHASILAN (janaan dibenarkan)
- PLOT-RINGKAS-SEGITIGA-LARANGAN-001 v1 DIKUNCI (kanun novel)
- Peristiwa BACKFILL-BAB01-08 DILAKSANAKAN — jam cerita 20 Mei 1996 (hari 81); 16 episod memor, 7 fakta pengetahuan, 20 diad, 7 keadaan watak
- KONTRAK-BAB09-SUBUH-BERJEMAAH-001 v002 DIKUNCI (kontrak adegan pertama Bab 09)
- Bab 01-08 prosa DIKUNCI dalam `Cerita/00_cerita/` (jangan sentuh)
- Bab 09 DIBUKA untuk jana semula; Bab 10 DITANGGUHKAN

## Cara jalankan (enjin)
```
pip install pyyaml cryptography tzdata
cd NOVEL_AUTHOR_OS_v1.6
python3 sistem_pengarang.py --help          # semua arahan
python3 sistem_pengarang.py v16 kesediaan    # semak keadaan sedia
```
Fail induk sistem: `00_KAWALAN/PANDUAN_INDUK_SISTEM_PENGARANG.md`

## Aliran kerja (ringkas)
1. Rangka adegan (6 baris pengarang) → `python3 sistem_pengarang.py rangka <fail> --keluaran <permintaan>`
2. Kontrak adegan → semak → skop-kunci → TANDATANGAN PENGGARANG (satu per artifak) → luluskan
3. `sediakan-luaran <permintaan> --direktori-keluaran <dir>` → pakej konteks
4. Tulis segmen (≤800 patah/adegan) → semak-bahasa → semak kanun → bentang
5. Peristiwa (urus_niaga) → transaksi keadaan → tandatangan pengarang

## Peraturan penting
- KEDIAMAN BUKAN KELULUSAN — draf tak boleh dikunci tanpa arahan pengarang
- Satu tandatangan pengarang setiap artifak/transaksi — jangan minta lebih
- Semak kanun WAJIB sebelum prosa baharu (`00_KAWALAN/PANDUAN_SEMAK_KANON.md`)
- Naratif = DBP baku; dialog = bebas loghat; era 1996
