# Migrasi peta rumah FELDA untuk Novel Author OS 1.7.0

Tarikh keputusan: 9 Disember 2026. Sumber: `Penambaikan.md` dan keputusan pengarang dalam sesi pemetaan ini. Versi enjin kekal **1.7.0**; data peta ini ialah **v6.0**.

## Skop yang disatukan

| ID lot | Rumah | Blok / lorong | Varian | Bilik |
|---|---|---|---:|---:|
| R001 | Nek Odah | 3 / 1 | 1 | 4 |
| R003 | Rozita | 3 / 1 | 3 | 4 |
| R024 | Naimah | 2 / 1 | 3 | 4 |
| R042 | Habibah | 1 / 1 | 3 | 4 |
| R132 | Halimah | 2 / 2 | 2 | 5 |
| R151 | Wahida | 1 / 2 | 3 | 4 |

Peta mempunyai **120 lot unik**, iaitu R001–R060 dan R101–R160. R061–R100 tidak diperuntukkan. Arah barat ke timur ialah Blok 3, 2, 1; setiap blok mempunyai Lorong 1 dan 2, masing-masing 20 lot. Lot ganjil di barat lorong menghadap timur; lot genap di timur lorong menghadap barat. Lorong belakang laterit 2.5 m mengikuti sisi barat R001–R019 dan jalur utara yang menuju Jalan Raya; jurang antara blok 30 m bukan jalan pintas. Hanya jurang belakang R132–R151 boleh dilalui kaki.

## Keputusan kanun dan batas masa

- **GP-01:** Rozita di R003 tidak dapat melihat tingkap B2 Nazri di R001. Ini mengatasi butiran garis pandang dalam `DISEMBER-BAB05-RAMBUT-055`; rekod lama kekal sebagai sejarah keputusan. Akses hadapan dan pergerakan di lorong belakang ialah garis pandang yang berlainan.
- **LOK-005:** Masjid Al-Awab ialah surau yang sama pada peta, pusat anggaran `(190, 221)`. Azan didengar jelas dari R001.
- **R132:** Megat masih suami Halimah. Dia tidur di B1 apabila pulang bermalam; kehadirannya pada malam tertentu perlu dinyatakan oleh adegan. Naimah ada kediaman sendiri di R024.
- **R151:** Pasangan Wahida dan kehadirannya sebagai penghuni **BELUM_DIPUTUSKAN** dalam pemetaan. Jangan menyimpulkan identiti pasangan daripada nama fail lama atau nota lama.
- **R001 selepas London:** Status penghuni dan rumah kosong **BELUM_DIPUTUSKAN**. Kematian Nek Odah tidak didaftarkan sebagai kejadian yang sudah berlaku melalui peta ini. Bahagian 2 belum bermula; lajur London dan selepas London hanya nota kerja bersyarat.

## Fail dan pembacaan enjin

- `02_KANON/PETA_PENEMPATAN_FELDA.yaml` merekod geometri, penomboran, jarak, garis pandang, enam rumah dan aturan penghuni.
- `02_KANON/PANDUAN_LOKASI.yaml` mengindeks peta; fail `LOK-001`, `002`, `003`, `005`, `006`, `007`, `009`, `010` dalam `02_KANON/PANDUAN_LOKASI/KAMPUNG/` dikemas kini. Dosier `WATAK-003` dan `WATAK-005` diselaraskan.
- `01_PROJEK/KEPUTUSAN_PENGARANG.yaml` menambah `DISEMBER-PETA-FELDA-108` sebagai keputusan baharu tanpa memadam keputusan terdahulu.
- Pembina konteks memuat peta sekali sebagai kanun `P1_KEBERGANTUNGAN` apabila fail lokasi kampung dipilih. Daftar fail mengiktiraf peta ini.
- Excel mengemas kini tab peta, daftar lot, pelan lantai, nota sumber dan tab **Penghuni**. Tiada pemilik direka untuk lot tanpa nama. Pelan lantai ialah skema relatif kepada pintu hadapan, bukan lukisan ukur bangunan.

## Perkara yang sengaja belum dimuktamadkan

Cadangan menyebut pintu belakang R001–R003 berjarak **5 m**, tetapi koordinat pintu individu belum ada. Angka itu kekal sebagai anggaran, bukan ukuran sah. Kedudukan tingkap B2 dalam pelan lantai skema juga memerlukan ukuran binaan sekiranya sudut pandang hendak diuji secara fizikal. Sebelum mengunci adegan yang bergantung pada tempoh perjalanan atau pandangan tepat, tandakan koordinat pintu dan tingkap. Jarak jalan lain dalam peta juga anggaran sumber cadangan.

Pra-prosa lama di `07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/` masih mengandungi petikan keputusan garis pandang lama. Ia bukan sumber kanun lokasi semasa dan hendaklah dijana semula jika digunakan untuk adegan baharu. Prosa yang telah dikunci dan artifak bertandatangan tidak diubah.

## Pengesahan

Ujian enjin: 267 lulus, 0 gagal. Ujian konteks khusus R001 memuat peta sekali dengan status `SEDIA`. Excel: 120 ID lot unik, 25 baris bilik/penghuni, enam rumah bernama, tiada sel ralat formula.
