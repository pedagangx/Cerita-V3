# SEBAB — gabungan LOK-022 ke LOK-004

Tarikh: 2026-12-10

## Masalah
LOK-004 dan LOK-022 ialah lokasi yang sama (Pasar Pagi Felda Jitra). Kedua-duanya menuntut ruang yang bertindih:

- LOK-004 pencetus `#pasarfelda`, nama_lain termasuk `#pasar_pagi`
- LOK-022 pencetus `#pasarpagi`, nama_lain termasuk `#pasarfelda`

Pengesan konflik melaporkan `PENCETUS_BERTINDIH: #pasarfelda → LOK-004, LOK-022`. Enjin boleh memuatkan fail yang salah bergantung susunan gelung.

## Keputusan
Gabung ke **LOK-004** kerana ia sudah `DILULUSKAN_DAN_DIKUNCI` dan memenuhi skema v2 penuh. Kandungan fizikal LOK-022 yang lebih tepat dipindahkan:

- penerangan tapak (gerai kekal, barisan ikan, waktu operasi)
- harga epok 1996
- peraturan pakaian dan rutin gerai Lokman-Rozita
- akses mengikut waktu operasi

Semua pencetus LOK-022 menjadi `nama_lain` LOK-004, jadi `#pasarpagi` dan `#geraiikan` masih berfungsi.

## Pulih
Salin `LOK-022_pasar_pagi_felda_jitra.yaml` kembali ke `02_KANON/PANDUAN_LOKASI/KAMPUNG/`, kemudian buang pencetus `#pasarpagi` dan `#geraiikan` daripada `nama_lain` LOK-004.
