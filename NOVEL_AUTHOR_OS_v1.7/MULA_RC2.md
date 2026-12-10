# Novel Author OS v1.6 RC2

## Apa yang berubah

RC2 menggunakan pelaksanaan bertandatangan dan storan berjurnal daripada ZIP v1.6 yang dilampirkan. Daripada RC1, RC2 membawa masuk memori episod peribadi, panduan dua fokus, pemilihan petikan kamera dan ruang, serta rancangan adegan intim yang kini melalui kontrak import yang sama dengan plot dan prosa.

| Perkara | RC1 | Lampiran v1.6 | RC2 |
|---|---|---|---|
| Kontrak hasil | Plot, adegan, rancangan intim dan segmen | Lima jenis hasil termasuk cadangan; laluan intim dikelaskan perkhidmatan khusus | Enam jenis hasil, termasuk cadangan dan rancangan intim yang disahkan |
| Rujukan | Tujuh fokus adegan dan seksyen kedudukan khusus | Katalog 2,688 petikan, carian ID dan profil bacaan tugas | Kedua-dua cara tersedia; hanya seksyen untuk tugas dimuatkan |
| Memori | Pemilik, watak berkaitan, cabang dan masa | Keadaan awal diluluskan, pembinaan semula peristiwa serta pengetahuan mengikut POV | Unjuran memori episod dan hubungan dibaca bersama keadaan bertarikh. Catatan peribadi ditapis mengikut masa, pemilik, pasangan dan cabang |
| Kelulusan dan pemulihan | Resit RSA menggunakan OpenSSL | Ed25519, lejar kelulusan sekali guna, transaksi dan titik semak berversi | Aliran Ed25519 v1.6 digunakan. Resit RSA RC1 dan kunci peribadi lama tidak dipindahkan secara automatik. Pengarang perlu menyemak artifak warisan sebelum meluluskannya semula |
| Gaya dan irama | Panduan aliran, pilihan fokus, ukuran median dan serpihan | Saringan bahasa, audit mutu dan ukuran irama warisan | Semakan bahasa harian turut menanda **lokasi** rentetan ayat pendek dan perenggan yang didominasi ayat pendek |
| Kesan hubungan | Akibat hubungan pada setiap detik | Medan deria, perubahan keadaan dan kontrak adegan | Sauh deria yang berubah makna, pasangan emosi–tubuh dan bukti arka watak selepas adegan diwajibkan dalam rancangan intim baharu |

Keadaan asal penghantaran ialah SEDIA_DRAF. Pakej ini mengekalkan fail watak dan kanun daripada lampiran. Tiada keputusan kreatif baharu dimuktamadkan. Kontrak semakan RC2 juga digunakan sebelum penguncian pelan intim. Apabila menggunakan data RC1, salin draf yang diperlukan ke projek baharu, terjemah medan kad yang ditambah dan dapatkan kelulusan pengarang semula.

Perbandingan mengikut laluan dan kandungan fail mendapati 495 fail dalam RC1 dan 525 dalam lampiran. Sebanyak 11 fail hanya ada dalam RC1, 41 hanya dalam lampiran dan 39 fail bernama sama mempunyai kandungan berlainan.

## Tiga perkara untuk penulis

**Sauh deria.** Pilih satu butiran yang watak boleh kesan dari kedudukannya. Piring yang berdenting boleh disangka tanda seseorang hendak beredar. Apabila orang itu mengalihkan cawannya untuk duduk lebih dekat, bunyi yang sama membawa makna lain. Medan `deria_utama` dan `perubahan_makna_sauh` merekodkan hubungan itu.

**Emosi dan tubuh bergerak seiring.** Dalam satu detik dan satu POV, hubungkan perubahan tubuh, tafsiran serta pilihan. Maya menarik tangannya kerana teringat janji yang dimungkiri. Idris hanya dapat melihat tangan itu beralih; dia perlu bertanya untuk mengetahui sebabnya. Gunakan `perubahan_tubuh`, `tafsiran_emosi`, `isyarat_pasangan` dan `pilihan`. Bertukar pemilik fokus pada detik yang jelas.

**Perkembangan watak melalui keintiman.** Tanya apa yang akan dilakukan watak secara berbeza selepas pengalaman ini. Jika Idris sebelum ini membaca diam sebagai persetujuan, bukti perubahannya mungkin muncul esok apabila dia menunggu jawapan Maya sebelum membuat keputusan bersama. Rancangan perlu menyertakan `kepercayaan_awal`, `pilihan_dalam_adegan`, `kesan_selepas` dan `bukti_adegan_susulan` untuk setiap peserta. Cadangan akibat hanya masuk ke dalam kanun selepas keputusan pengarang.

## Irama naratif

Versi terdahulu mengira ayat hingga tiga perkataan sebagai pendek. RC2 menambah dua amaran editorial dalam semak-bahasa. Tiga ayat narator berturut-turut dengan enam perkataan atau kurang mencetuskan amaran. Bagi perenggan dengan sekurang-kurangnya enam ayat, amaran tambahan muncul apabila sekurang-kurangnya 60% ayat berada dalam julat itu. Nombor perenggan, kedudukan rentetan dan panjang ayat dipaparkan. Dialog bertanda petik dan petikan terlindung dikecualikan. Semak konteks dahulu sebelum menyunting.

**Sebelum:** Maya mengangkat cawan itu. Dia menahan nafas sebentar. Dia memandang tangan Idris.

**Selepas:** Maya sudah mengangkat cawan ke bibir ketika dia nampak tangan Idris terhenti di atas meja. Dia meletakkan cawan itu kembali. Kali ini dia mahu mendengar jawapannya dahulu.

Pada teks prosa Bab 2 yang dibekalkan, ukuran warisan mengesan 231 ayat narator, median lapan perkataan dan 42 ayat yang panjangnya sehingga tiga perkataan. Saringan RC2 menandakan perenggan 32, 37 dan 39 mengikut pemisah perenggan dalam fail. Manuskrip asal tidak disunting.

## Menjalankan contoh

```sh
python sistem_pengarang.py konteks 12_RINTIS/PROJEK_RINTIS_MINIMUM/rancangan_dua_fokus_rc2.yaml --keluaran sesi/dua.yaml
python sistem_pengarang.py arahan sesi/dua.yaml --keluaran sesi/arahan.md
python sistem_pengarang.py semak-bahasa 07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/BAB_02_ILMU_YANG_DIANGKAT.yaml --keluaran sesi/irama.yaml
python sistem_pengarang.py uji
```

Untuk prosa produksi, kaitkan kontrak adegan yang diluluskan. Jika turut merujuk rancangan intim, nyatakan ID serta versi rancangan dalam artifak_rujukan dan aktifkan adegan_ialah_intim. Enjin memilih detik untuk POV serta segmen semasa. Penyemak menilai struktur, sumber dan irama; pengarang menilai sama ada pilihan dan perubahan watak benar-benar meyakinkan. Ujian tempatan menggunakan respons sintetik tanpa memanggil API model.
