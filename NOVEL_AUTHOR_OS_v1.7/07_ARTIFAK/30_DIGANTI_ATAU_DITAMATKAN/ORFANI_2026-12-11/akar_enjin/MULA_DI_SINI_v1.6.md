# Novel Author OS v1.6 RC2

**Keluaran 6 Disember 2026 • Bahasa Melayu • Enjin penulisan dengan semakan keadaan dan kelulusan pengarang**

Pakej ini menaik taraf v1.5.1. Fail asal, ID watak, nama fail kanun dan bahan sejarah dikekalkan. Tujuh laluan penjanaan disokong: cadangan, plot ringkas, plot terperinci, rancangan adegan, rancangan intim dua fokus, prosa dan rintis neutral. Laluan pentadbiran lama kekal dalam daftar; ia tidak secara automatik menjadi laluan penjanaan yang disokong.

Status permulaan ialah **SEDIA_DRAF**. Tiada kunci pengarang sebenar, kelulusan baharu atau fakta cerita direka semasa naik taraf. Penulisan prosa kanun dan transaksi keadaan memerlukan konfigurasi serta pengesahan keadaan awal. Rintis neutral boleh diuji terus.

## Mula dengan rintis

Diuji pada Linux, Python 3.12.16. Pasang keperluan dalam persekitaran Python projek. Windows dan macOS belum diuji dalam keluaran ini.

```bash
python -m pip install -r keperluan.txt
python sistem_pengarang.py status
python sistem_pengarang.py v16 kesediaan
python sistem_pengarang.py uji
python sistem_pengarang.py sediakan-luaran 12_RINTIS/PROJEK_RINTIS_MINIMUM/permintaan_konteks.yaml --direktori-keluaran 12_RINTIS/pelaksanaan/demo-v16
```

Perintah terakhir menyediakan `pakej_konteks.yaml` dan `arahan.md`. Berikan **arahan yang telah dibina** kepada AI. Simpan respons lengkap sebagai fail teks, kemudian import:

```bash
python sistem_pengarang.py import-luaran 12_RINTIS/pelaksanaan/demo-v16/respons.txt --konteks 12_RINTIS/pelaksanaan/demo-v16/pakej_konteks.yaml
```

Gunakan direktori dan ID pakej baharu bagi cubaan baharu. Fail sedia ada tidak ditindih. Respons rintis sentiasa draf dan tidak boleh dikunci sebagai kanun projek. Tiada API model dipanggil oleh arahan ini.

## Fail yang perlu dibaca

| Keperluan | Fail utama |
|---|---|
| Penggunaan, kelulusan dan pemulihan | [PANDUAN_PENGGUNAAN_v1.6.md](PANDUAN_PENGGUNAAN_v1.6.md) |
| Arahan ringkas kepada AI | [ARAHAN_AI_v1.6.md](ARAHAN_AI_v1.6.md) |
| Pilihan fail mengikut tugas | [PROFIL_BACAAN_TUGAS_V16.yaml](../../../../00_KAWALAN/PROFIL_BACAAN_TUGAS_V16.yaml) |
| Kontrak keluaran setiap peringkat | [KONTRAK_KELUARAN_V16.yaml](../../../../00_KAWALAN/KONTRAK_KELUARAN_V16.yaml) |
| Apa yang berubah dan batas bukti ujian | [NOTA_KELUARAN_v1.6.md](NOTA_KELUARAN_v1.6.md) |
| Penutupan 23 dapatan audit | [DAFTAR_PEMBETULAN_V16.yaml](../../../../09_REKOD/DAFTAR_PEMBETULAN_V16.yaml) |

**Batas utama:** penggunaan fail dalam chat sahaja masih bergantung pada pematuhan model. Pengesahan hash, tandatangan, kunci proses dan transaksi hanya dikuatkuasakan apabila kod Python dijalankan melalui perintah yang disediakan. Mutu sastera, ketepatan semua fakta dan keaslian dialek masih memerlukan semakan pengarang.

Manifest hash setiap fail keluaran: `MANIFEST_SHA256.json`. Hash mengesan perubahan fail; ia bukan tandatangan penerbit atau kelulusan kanun.
