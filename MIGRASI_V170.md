# Segitiga Larangan — Novel Author OS 1.7.0

Pakej penuh ini dibina daripada lampiran 1.6.2, yang telah mengandungi seluruh patch RC2. Struktur cerita, kanun, artifak terkunci, rekod sejarah dan perkhidmatan tandatangan dikekalkan. `VERSI` mengenal pasti edisi aplikasi; `versi_skema` 1.6.0 pada rekod lama tidak ditukar supaya rekod bertandatangan kekal boleh disemak. Tiada prosa Bab 01–08 ditulis semula dan tiada kelulusan baharu dikeluarkan.

| Cadangan PDF | Keputusan 1.7.0 | Sebab |
|---|---|---|
| Median naratif dilapor, bukan sasaran lulus/gagal | Dilaksana dalam audit mutu dan laporan semak bahasa | Mengelak ayat menjadi panjang secara paksa |
| Nama pada peralihan stesen, suara POV dan satu fokus deria | Digabung dalam panduan baharu serta arahan model | Mengelak kekaburan dan pertindihan dengan panduan RC2 |
| Inventori ruang, pakaian, cahaya dan bunyi | Digabung sebagai semakan kesinambungan yang relevan | Menjaga logik tanpa memaksa katalog |
| Deria, reaksi tubuh dan emosi bergerak serentak; perkembangan watak | Kekal daripada RC2, diperjelas dalam panduan | Pelan dua fokus dan memori episod sudah tersedia |
| Tiga baris pengisytiharan dan nota selepas prosa | Hanya digunakan sebagai persediaan editorial | Kontrak keluaran enjin mempunyai format wajib sendiri |
| Kuota potongan, dialog, panjang, pengulangan dan respons tubuh | Tidak dijadikan syarat automatik | Boleh bertentangan dengan adegan, agensi dan persetujuan |
| POV satu adegan dalam Cerita dan putaran detik dalam enjin | Dijelaskan menurut jenis tugas | Kedua-dua aturan wujud dalam sumber 1.6.2 |

**Operasi:** Jalankan `python3 sistem_pengarang.py uji` dalam folder enjin. Kesediaan projek dan kelulusan yang telah ditandatangani masih mengikut aliran asal. Arahan pembaca baharu terdapat pada `NOVEL_AUTHOR_OS_v1.7/03_GAYA/PANDUAN_PROSA_V170.md`. Fail asal `README_MIGRASI.md` dikekalkan sebagai rekod penghantaran 1.6.2, manakala dokumen ini ialah panduan migrasi semasa.

**Keselamatan:** Lampiran asal mengandungi `kunci_pengarang.bin`. Pakej penuh mengekalkannya untuk keserasian tandatangan; simpan arkib secara peribadi dan jangan terbitkannya secara terbuka.

**Pengesahan:** Ujian deterministik menggunakan fixture keadaan kosong RC2 dalam salinan sementara kerana lampiran 1.6.2 sudah aktif. Fail keadaan produksi, kanun, prosa terkunci dan resit tidak dipinda untuk ujian. Perbandingan bait terhadap ZIP 1.6.2 mengesahkan 77 fail kanun, 8 artifak terkunci, 33 fail keadaan dan 18 fail prosa cerita kekal identik. Semakan model secara langsung tidak termasuk dalam ujian automatik; hasil prosa masih perlu dibaca pengarang.
