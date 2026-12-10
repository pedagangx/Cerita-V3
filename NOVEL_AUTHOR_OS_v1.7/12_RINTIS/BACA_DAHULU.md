# Menjalankan contoh rintis

Contoh Maya dan Idris menguji penghantaran konteks serta penerimaan respons melalui fail. Had bagi seluruh respons ialah 800 patah perkataan. Contoh ini mengandungi satu segmen terakhir dan berada di luar kanon *Segitiga Larangan*.

Dari direktori utama sistem, jalankan setiap perintah mengikut turutan.

```
python sistem_pengarang.py semak-rintis
python sistem_pengarang.py konteks 12_RINTIS/PROJEK_RINTIS_MINIMUM/permintaan_konteks.yaml --keluaran 12_RINTIS/pelaksanaan/contoh-konteks.yaml
python sistem_pengarang.py arahan 12_RINTIS/pelaksanaan/contoh-konteks.yaml --keluaran 12_RINTIS/pelaksanaan/contoh-arahan.md
python sistem_pengarang.py import-respons 12_RINTIS/PROJEK_RINTIS_MINIMUM/contoh_respons.txt --konteks 12_RINTIS/pelaksanaan/contoh-konteks.yaml --keluaran 07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/contoh-rintis.yaml
python sistem_pengarang.py semak-bahasa 07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/contoh-rintis.yaml --keluaran 09_REKOD/LAPORAN_PELAKSANAAN/contoh-bahasa.yaml
```

Gunakan nama keluaran baharu apabila mengulangi contoh. Program melindungi fail yang sudah wujud. Respons contoh membolehkan penghurai diuji tanpa menghubungi mana-mana penyedia.

Untuk menggunakan model sebenar, pilih penyedia yang membenarkan tugas tersebut, rekodkan perakuan dalam permintaan dan gunakan perintah `sediakan-luaran`. Salin arahan ke model, simpan respons asal, kemudian gunakan `import-luaran` bersama pakej konteks yang sama. Dalam folder `pelaksanaan/rintis-800-perkataan-disahkan` terdapat contoh pakej konteks dan arahan yang dibina dengan versi 1.5.
