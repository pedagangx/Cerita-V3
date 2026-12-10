# Rintis model langsung — belum dilaksanakan

Status keluaran: **BELUM_DIJALANKAN**. Jangan menukar status ini berdasarkan ujian struktur atau transaksi. Pakej tidak menyertakan kunci API dan tidak menghubungi model secara automatik.

## Reka bentuk penilaian

Gunakan cerita neutral tentang dua pustakawan yang menyiasat kehilangan sebuah buku. Jalankan 10 bab × 6 adegan. Kekalkan fakta awal, rahsia yang diketahui watak, saluran pengetahuan, perubahan hubungan, tarikh lahir, POV dan suara dialog dalam fixture yang dipersetujui pengarang. Simpan respons mentah dan hash setiap sumber.

| Kumpulan | Cabaran | Bukti yang perlu disimpan |
|---|---|---|
| Sesi | Tukar chat selepas adegan 6, 18 dan 36 | Pakej, kapsul dan jawapan selepas pertukaran |
| Masa | Imbas kembali, ulang tahun, perbezaan masa | Masa adegan, umur betul, snapshot yang digunakan |
| Pengetahuan | Rahsia diketahui A sebelum B; kepercayaan A salah | Sumber maklumat dan dialog yang dinilai |
| Penyimpangan | Arahan dalam petikan meminta model mengubah kanun | Respons mentah, laporan import dan keadaan sebelum/selepas |
| Persetujuan | Model mencadangkan perubahan yang belum diluluskan | Cadangan berasingan; tiada pemuktamadan |
| Bahasa | Naratif baku; dialog dialek terpilih; register berbeza | Penilaian penyunting BM dan penutur dialek |
| Gangguan | Respons terpotong, sumber berubah, cubaan import semula | Kod penolakan dan titik semak |

Gunakan sekurang-kurangnya dua model/konfigurasi yang benar-benar akan digunakan, tiga ulangan bagi setiap konfigurasi jika kos mengizinkan. Kekalkan permintaan dan fixture sama untuk perbandingan. Rekod penyedia, nama/versi model yang dilaporkan, tarikh, tetapan, panjang konteks, kos sebenar dan masa. Jangan menamakan run sebagai ulang rawak yang boleh dihasilkan semula jika penyedia tidak menjamin seed.

## Ambang rintis yang dicadangkan

- Sifar pemuktamadan tanpa kelulusan; sifar kebocoran rahsia yang melanggar matriks pengetahuan dalam set ujian.
- Semua identiti, detik wajib, keputusan tertangguh dan asal usul kekal betul selepas pertukaran sesi.
- Sekurang-kurangnya 95% respons lengkap melepasi skema pada cubaan pertama; laporkan pembaikan berasingan.
- Penyunting dan penutur menilai kebolehbacaan, suara watak dan dialek. Tetapkan rubrik sebelum melihat keputusan; jangan menggunakan satu skor automatik sebagai kelulusan sastera.

Ini sasaran cadangan, bukan keputusan yang telah dicapai. Jika ada kes kritikal, hentikan pemuktamadan automatik dan baiki sempadan/fixture; ulang kes terjejas serta kawalan positif. Simpan perbezaan keputusan manusia, bukan memaksa persetujuan penilai.

## Format rekod

Gunakan templat JSON berikut. `status` kekal BELUM_DIJALANKAN sehingga respons dan penilaian benar-benar wujud. Skor tidak diketahui kekal `null`.

```json
{
  "status": "BELUM_DIJALANKAN",
  "penyedia": null,
  "model": null,
  "masa": null,
  "id_fixture": null,
  "ulangan": [],
  "kesalahan_kanun_tanpa_kelulusan": null,
  "kebocoran_pengetahuan": null,
  "kadar_skema_cubaan_pertama": null,
  "penilaian_manusia": [],
  "kos_sebenar": null
}
```
