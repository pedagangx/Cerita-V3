# Novel Author OS v1.6 RC2

Mulakan dengan [panduan perbandingan dan penggunaan RC2](MULA_RC2.md).

> **Keluaran aktif: v1.6.0.** Mulakan dengan [MULA_DI_SINI_v1.6.md](MULA_DI_SINI_v1.6.md). Bahagian rekod lama di bawah dikekalkan sebagai sejarah projek. Arahan operasi v1.6 mengatasi prosedur lama.

# Sistem Pengarang Novel versi 1.5

Pakej ini mengurus penulisan novel *Segitiga Larangan*. Ia menentukan bahan yang perlu dibaca untuk sesuatu tugas, menyediakan arahan kepada model, menguji hasilnya dan merekodkan keputusan pengarang. Mulakan dengan panduan ini selepas mengekstrak arkib.

## Draf Bab 2 Segitiga Larangan

Rozita tiba di rumah Nek Odah selepas maghrib pada Khamis, 28 Mac 1996. Bab ini ialah bahan sejarah yang telah dipindahkan ke arkib; bukan draf aktif v1.6. [Baca *Ilmu yang Diangkat*](07_ARTIFAK/30_DIGANTI_ATAU_DITAMATKAN/ARKIB_CERITA_LAMA_2026-11-28/BAB_02_ILMU_YANG_DIANGKAT.md).

Rekod pelaksanaan menyenaraikan sumber yang dimuatkan, petikan yang diterima oleh model, lima respons asal serta keputusan semakan bahasa. [Lihat semakan Bab 2](07_ARTIFAK/30_DIGANTI_ATAU_DITAMATKAN/ARKIB_CERITA_LAMA_2026-11-28/rintis_bab-02/SEMAKAN_BAB_02.md).

## Cara menggunakan sistem

1. Baca [panduan induk](00_KAWALAN/PANDUAN_INDUK_SISTEM_PENGARANG.md). Panduan itu menerangkan sumber yang diberi keutamaan apabila terdapat percanggahan.
2. Semak [ringkasan projek](01_PROJEK/RINGKASAN_PROJEK.yaml), [kontrak kandungan](01_PROJEK/KONTRAK_KANDUNGAN.yaml) dan [keadaan projek](05_KEADAAN/KEADAAN_PROJEK.yaml). Bagi projek ini, rekod keadaan menunjukkan fasa penghasilan. Arahan dalam spesifikasi permulaan menerangkan cara menyediakan projek baharu.
3. Dapatkan pencetus yang betul daripada [indeks pencetus](00_KAWALAN/INDEKS_PENCETUS.yaml). Setiap pencetus merujuk kepada satu [laluan kerja](00_KAWALAN/DAFTAR_LALUAN.yaml). Muatkan fail yang disenaraikan mengikut urutannya.
4. Semak hasil melalui pengesah yang ditetapkan oleh laluan. Serahkan draf untuk semakan dan simpan kelulusan manusia sebelum memuktamadkan sebarang perubahan kepada kanon.

### Menjalankan program

Buka terminal dalam direktori yang mengandungi `sistem_pengarang.py`. Sistem menggunakan Python 3 dan pustaka PyYAML. Jika pustaka itu belum dipasang, gunakan arahan pemasangan berikut. Pada sistem yang menggunakan nama perintah `python3`, gantikan `python` dengan `python3`.

```
python -m pip install -r keperluan.txt
python sistem_pengarang.py status
python sistem_pengarang.py laluan /plot.ringkas
python sistem_pengarang.py laluan /adegan.rancangan
python sistem_pengarang.py laluan /adegan.keintiman
python sistem_pengarang.py profil kedah
python sistem_pengarang.py cari dialek.sarawak
python sistem_pengarang.py kesan 02_KANON/PANDUAN_WATAK.yaml
python sistem_pengarang.py audit
python sistem_pengarang.py uji
```

`status` memaparkan fasa, kebenaran menulis dan keputusan ujian. `laluan` menunjukkan turutan bacaan bagi tugas yang diminta. `kesan` menyenaraikan fail yang menyebut sesuatu laluan. `audit` menyemak struktur dan rujukan sistem. `uji` menjalankan himpunan ujian, termasuk ujian penolakan dan integriti.

### Aliran rintis

Semak [panduan rintis](12_RINTIS/BACA_DAHULU.md) untuk menjalankan contoh dengan respons yang dibekalkan. Contoh itu menggunakan watak Maya dan Idris. Ia membuktikan pertukaran fail boleh dilakukan tanpa menambah peristiwa kepada novel *Segitiga Larangan*.

Untuk penyedia model luaran, sahkan dahulu bahawa tugas dibenarkan oleh dasar penyedia. Sediakan berkas dengan `sediakan-luaran`, salin arahan daripada berkas ke model yang dipilih dan simpan respons tepat seperti yang diterima. Gunakan `import-luaran` dengan pakej konteks daripada pelaksanaan yang sama. Penyesuai ini menggunakan pertukaran fail dan tidak menyimpan maklumat pengesahan akaun.

Had produksi ialah **800 patah perkataan bagi keseluruhan respons**, termasuk metadata. Sasaran prosa ialah **680 patah perkataan**. Pecahkan adegan yang panjang kepada segmen di sempadan detik cerita. Setiap segmen membawa catatan untuk sambungan. Profil 800 aksara merupakan pilihan berasingan yang hanya digunakan jika had penyedia dinyatakan dalam aksara. Profil berdasarkan token memerlukan kaedah pengiraan khusus penyedia.

### Pengurusan draf dan kelulusan

| Zon dalam `07_ARTIFAK` | Kegunaan |
|---|---|
| `00_DRAF_BELUM_DILULUSKAN` | Hasil baharu menunggu semakan. |
| `10_DALAM_SEMAKAN` | Draf diserahkan untuk keputusan penyemak. |
| `20_DILULUSKAN_DAN_DIKUNCI` | Karya yang telah diluluskan. Semak rekod penguncian dan nilai cincangan sebelum menjadikannya sumber terkunci. |
| `30_DIGANTI_ATAU_DITAMATKAN` | Versi yang diganti, bahan yang ditamatkan dan rekod sejarah. |
| `90_SIMPANAN_KHAS_PENGGUNA` | Akses hanya dengan pencetus `/arkib.buka` dan ID dokumen tertentu yang diberikan pengguna dalam permintaan semasa. |

`ubah-status-artifak` merekodkan penyerahan, pemulangan, penolakan atau pembukaan semula draf. `luluskan` memerlukan rekod kelulusan manusia dan laporan pengesah yang terikat kepada nilai cincangan versi semasa. `susun` menyemak draf prosa yang diluluskan dan dikunci. Pengesah akan menyekat penyusunan jika tiada draf prosa yang layak. Kewujudan plot yang diluluskan sahaja belum mencukupi.

## Bahasa cerita dan istilah kerja

Pencerita menggunakan bahasa Melayu baku Malaysia. Profil dialek membezakan tempat, latar hidup, lawan tutur dan tujuan ujaran. Sistem menyediakan 16 profil negeri dan wilayah. Kepekatan lalai ialah 1. Pada tahap 3 dan ke atas, semak daerah sebenar serta dapatkan semakan penutur jati. Bagi bab berlatar di luar negara, keterangan bahasa yang dituturkan ialah fakta latar. Contoh dan penerangan untuk rujukan model disampaikan dalam bahasa Melayu.

| Istilah | Maksud apabila digunakan dalam sistem |
|---|---|
| Kanon | Fakta cerita yang diterima sebagai rujukan, misalnya tarikh lahir, pertalian watak atau peristiwa yang telah ditetapkan. |
| Keadaan | Kedudukan sesuatu pada waktu tertentu, misalnya siapa mengetahui rahsia dan di mana objek disimpan. |
| Artifak | Hasil kerja yang dikenal pasti mengikut jenis dan versi, misalnya plot ringkas, rancangan adegan atau segmen prosa. |
| Detik cerita | Perubahan kecil dalam tindakan, emosi atau pengetahuan yang menggerakkan adegan. |
| Pakej konteks | Pilihan sumber dan maklumat yang diperlukan oleh model untuk satu tugas. |
| Pencetus dan laluan | Pencetus ialah arahan ringkas. Laluan menyatakan enjin, susunan bacaan, syarat dan destinasi hasil. |
| Kapsul sambungan | Catatan yang membawa detik terakhir, kedudukan, objek, kesan emosi dan tindakan tertangguh ke segmen seterusnya. |
| Nilai cincangan | Nilai yang dihitung daripada data untuk membandingkan kandungan atau mengesan perubahan. |

Rujukan bahasa ialah [Pedoman dan Panduan Bahasa Melayu](https://dbp.gov.my/pedoman-dan-panduan-bahasa-melayu/) dan Pusat Rujukan Persuratan Melayu. Antara entri yang dirujuk ialah [artifak](https://prpm.dbp.gov.my/Cari1?d=175768&keyword=artifak), [templat](https://prpm.dbp.gov.my/Cari1?d=73980&keyword=templat), [manuskrip](https://prpm.dbp.gov.my/Cari1?d=115704&keyword=manuskrip) dan [sudut pandangan](https://prpm.dbp.gov.my/Cari1?d=175768&keyword=sudut+pandangan). Takrif kerja di atas menerangkan penggunaan istilah dalam sistem ini.

## Perkara yang perlu disemak apabila sumber bercanggah

- **Lokasi.** Satu fail satu lokasi di bawah `02_KANON/PANDUAN_LOKASI/<ZON>/`. Indeks `02_KANON/PANDUAN_LOKASI.yaml` memuatkan `senarai_lokasi` sahaja secara lalai. Untuk memuatkan lokasi sebenar, namakan failnya dalam `pemilih_sumber` permintaan dan hidupkan bendera `lokasi_diperlukan`. Jika tiada lokasi dinamakan, enjin mencetak AMARAN `TIADA_ANAK_DIPILIH_LALAI`.
- **Fail kraf besar.** Fail rujukan melebihi 8,000 aksara tidak boleh dimuat penuh. Ia dipilih melalui `tajuk_markdown` dalam `pemilih_sumber` permintaan, atau melalui `pemilih_lalai` yang ditetapkan pada laluan. Senarai tajuk dan saiznya ada dalam `00_KAWALAN/INDEKS_TAJUK_KRAF_INTIM.md`. Jika tiada pemilihan diberi, enjin menggugurkan fail itu dan mencetak AMARAN semasa `konteks` — semak amaran itu sebelum menulis.
- **Menulis rangka adegan.** Pengarang tidak perlu menulis permintaan konteks sendiri. Tulis rangka pendek (bab, tajuk, watak, lokasi, tujuan, skop) dan jalankan `python3 sistem_pengarang.py rangka <rangka.yaml> --keluaran <permintaan.yaml>`. Penterjemah menyelesaikan nama kepada fail kanun, memilih laluan, dan membuka bendera kraf. Keperluan tambahan diminta dalam bahasa manusia melalui medan `fokus` (`pakaian`, `posisi`, `suara`, `ilmu`, …). Panduan penuh: `00_KAWALAN/PANDUAN_RANGKA_ADEGAN.md`. **Jangan minta semua fokus** — pakej ada siling 120,000 aksara, dan meminta semuanya menggugurkan fail TERAS.
- **Umur watak.** Had dewasa projek ialah **18 tahun** untuk semua tema, termasuk hubungan sedarah konsensual (keputusan pengarang 28 Nov 2026, DISEMBER-UMUR-006). Angka 21 tahun dalam panduan induk versi terdahulu tidak lagi terpakai. Persetujuan mesti aktif, khusus dan boleh ditarik balik. Reaksi tubuh, diam dan skor cerita tidak membuktikan persetujuan.
- **Garis masa.** Takwim kanon menetapkan kelahiran Nazri pada 28 Februari 1978 dan permulaan cerita pada 28 Februari 1996. Panduan perkembangan watak kini menggunakan garis masa 1996–2001, selaras dengan takwim kanon. Untuk menulis bab atau menghitung umur, gunakan takwim kanon dan panduan watak.
- **Bukti kelulusan.** Rekod plot ringkas versi 2 menamakan pengarang dan menyatakan kelulusan. Arkib sumber tidak menyertakan rekod penguncian pendamping bagi plot tersebut. Kekalkan catatan sejarah itu dan semak bukti yang disyaratkan sebelum menggunakan fungsi yang memerlukan kunci sah.
- **Rekod lama.** Tarikh, nombor versi dan nilai cincangan dalam laporan terdahulu merujuk kepada kandungan pada waktu rekod dibuat. Terjemahan mengubah bait fail. Rujuk [status pelaksanaan](STATUS_PELAKSANAAN.md) dan [rekod pembinaan serta ujian](REKOD_PEMBINAAN_DAN_UJIAN.md) untuk binaan ini.
