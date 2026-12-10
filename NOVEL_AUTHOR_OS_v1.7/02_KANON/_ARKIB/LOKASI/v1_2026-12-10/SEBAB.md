# SEBAB — arkib lokasi v1

Tarikh: 2026-12-10

## Apa berubah
Semua 25 fail lokasi ditukar daripada SKEMA-LOKASI-1 (blok `gasting` longgar, 29-40 baris bercampur) kepada SKEMA-LOKASI-2:

- `gasting` dipecah kepada `risiko_intim`, `fungsi_naratif`, `nota_penulisan` dan `ciri_sensori.rasa`.
- Medan dikilatkan dalam satu susunan tetap; medan wajib dilengkapkan.
- `pelan_lantai` berstruktur ditambah pada setiap lokasi (25/25).
- `prop` dan `objek_seks` ditambah pada setiap lokasi (25/25).
- Blok fasa (Prolog/Bab) dibuang kerana boleh diterbitkan daripada STATE.md.

## Kesan
- Purata saiz fail: 7,639 ke 5,891 bait (turun 23%).
- Isi kanun dikekalkan; tiada fakta dibuang melainkan pengulangan.
- Enjin masih menyelesaikan 25/25 nama lokasi.

## Pulih
Salin kandungan folder ini kembali ke `02_KANON/PANDUAN_LOKASI/`, kemudian jalankan `python 11_ALAT/bina_semula_daftar.py`.
