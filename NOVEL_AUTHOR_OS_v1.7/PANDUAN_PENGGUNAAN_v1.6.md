# Panduan penggunaan Novel Author OS v1.6 RC2

## 1. Dua cara penggunaan

**Chat dengan lampiran:** gunakan arahan AI dan fail terpilih untuk membantu perbincangan. Scene card, kapsul dan lejar mengurangkan pergantungan pada sejarah perbualan. Model masih boleh tersalah tafsir atau mengabaikan arahan. Muat naik fail tidak menjalankan kawalan Python secara automatik.

**Pelaksanaan setempat:** kod membina konteks, memeriksa sumber, menyediakan arahan, mengimport hasil dan mengawal pemuktamadan. Pertukaran dengan AI masih manual; pakej ini belum menghubungkan API atau memilih penyedia model bagi pihak pengarang. Pilih penyedia dan tugasan yang dibenarkan sebelum menggunakannya.

Python 3.12.16, PyYAML 6.0.3, cryptography 50.0.0 dan Linux digunakan dalam ujian. `tzdata` dibekalkan sebagai keperluan agar pangkalan zon masa tersedia. Gunakan folder salinan untuk percubaan pertama.

## 2. Bacaan mengikut tugas

Fail kawalan digunakan oleh kod tanpa perlu disalin seluruhnya ke dalam arahan model. Kandungan cerita diambil melalui profil, pemilih medan, tajuk Markdown dan ID petikan. Setiap pakej membawa senarai fail, hash, sebab pemilihan dan ukuran. Sumber pilihan yang digugurkan kerana bajet direkodkan. Sumber wajib tidak boleh diturunkan keutamaan atau digugurkan untuk memaksa pakej menjadi SEDIA.

| Peringkat | Sumber khusus | Keluaran dan syarat |
|---|---|---|
| Cadangan | `01_PROJEK/RINGKASAN_PROJEK.yaml`, `KONTRAK_NARATIF.yaml`, `KONTRAK_KANDUNGAN.yaml`, keputusan editorial berkaitan | CADANGAN; pilihan dan kesan kanun kekal cadangan |
| Plot ringkas | Sumber projek + medan terpilih `02_KANON/PANDUAN_NOVEL.yaml`, jalinan/janji cerita | PLOT_RINGKAS; tiada pertukaran automatik kepada prosa |
| Plot terperinci | Sumber projek + PLOT_RINGKAS yang dikunci, melalui ID dan versi tepat | PLOT_TERPERINCI; mesti menyatakan ID plot ringkas sumber |
| Rancangan adegan | PLOT_TERPERINCI terkunci + keadaan pada masa adegan, watak/lokasi yang dipilih | KONTRAK_ADEGAN; POV, masa, tujuan, halangan, perubahan dan peta detik |
| Prosa | KONTRAK_ADEGAN terkunci + fail setiap watak adegan + keadaan masa/POV + gaya naratif + kapsul segmen terdahulu jika ada | SEGMEN_PROSA; projek/asas mesti sedia; bab, adegan, masa dan detik sepadan dengan kontrak |
| Rintis neutral | Konteks rekaan dalam permintaan, gaya serta petikan bahasa/dialog terpilih | Draf bukan kanun; tidak boleh dipromosi menjadi kanun projek |

Semua enam laluan mempunyai panduan induk ringkas, `03_GAYA/LARAS_BAHASA.yaml` dan `04_ENJIN/24_ENJIN_KONTRAK_TUGAS.yaml`. Laluan prosa turut menggunakan fail gaya yang ditetapkan profil. **Senarai lengkap yang berkuasa ialah `00_KAWALAN/PROFIL_BACAAN_TUGAS_V16.yaml`.**

Watak dan lokasi tidak dimuatkan secara pukal. Namakan fail dalam `pemilih_sumber`. Medan identiti minimum ditambah oleh kod. Bendera yang diaktifkan tetapi tidak disokong, atau pemilih yang tidak digunakan, disekat supaya permintaan tidak diabaikan secara senyap. Bahan besar dalam `06_BAHAN_RUJUKAN` dimuatkan mengikut petikan sahaja.

```yaml
pemilih_sumber:
  02_KANON/PANDUAN_WATAK/WATAK-001_NAZRI.yaml:
    yaml_laluan: [id_watak, watak.nama_penuh, watak.suara_penanda]
profil_dialek: [kedah]
```

Contoh menggunakan fail watak sedia ada. Gunakan nama tepat daripada indeks bagi watak lain. Pilih hanya medan yang benar-benar wujud. Panduan bab masa hadapan dan butiran peribadi watak lain tidak patut dimasukkan ke tugas prosa POV tanpa sebab yang jelas.

Cari petikan tanpa memuatkan seluruh perpustakaan:

```bash
python sistem_pengarang.py v16 cari-petikan "Pemeriksaan baku minimum" --had 5
```

Masukkan ID yang dipulangkan ke `id_rujukan: [RUJ-...]`. Maksimum 12 petikan setiap permintaan. Carian menggunakan padanan kata pada tajuk/topik, bukan carian semantik. Katalog menandakan asal sumber dan status pengesahan; pengindeksan tidak mengesahkan kebenaran atau hak penggunaan sumber.

## 3. Identiti dan bajet tugas

Tetapkan `id_permintaan`, `id_pakej`, `id_laluan`, profil model dan `tugas.id_tugas`. Tugas mengandungi `tujuan` atau `arahan_kerja`. Bagi adegan: masa ISO, POV, ID watak, ID bab/adegan dan urutan yang sepadan. Rujukan artifak memerlukan `id_dokumen`, integer `versi` positif dan `peranan` yang betul.

```yaml
artifak_rujukan:
  - id_dokumen: KONTRAK-ADEGAN-YANG-DILULUSKAN
    versi: 1
    peranan: sumber_rujukan_adegan_kontrak
segmen:
  indeks: 1
  senarai_id_detik: [B01, B02]
  segmen_terakhir: false
```

Lima skema keluaran mempunyai medan wajib dan jenis data yang berbeza. `true`/`false` mestilah boolean; urutan mestilah integer positif; nilai `null` tidak menggantikan teks wajib. Kunci YAML pendua, alias, medan tidak dikenali dan respons tidak lengkap ditolak.

Profil utama mengehadkan keseluruhan respons kepada 800 perkataan. Bajet konteks merangkumi arahan akhir, tugas, sumber, templat dan simpanan 6,400 aksara bagi respons, dengan had 60,000 aksara. Simpanan aksara ialah anggaran perancangan, **bukan pengiraan token atau jaminan 800 perkataan sentiasa muat dalam 6,400 aksara**. Import tetap menguatkuasakan unit sebenar profil. Had token tepat belum diaktifkan tanpa pembahagi token penyedia. Pecahkan plot panjang kepada tugas beridentiti lebih kecil; jangan mengorbankan medan wajib.

## 4. Sambungan adegan dan pertukaran chat

Import segmen pertama, kemudian rujuk fail serta hash segmen itu dalam permintaan berikutnya:

```yaml
segmen_sebelum:
  laluan_fail: 07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/SEGMEN-001__v001.yaml
  sha256: GANTIKAN_DENGAN_HASH_FAIL_SEBENAR
segmen:
  indeks: 2
  senarai_id_detik: [B03]
  segmen_terakhir: true
```

Pembina membaca kapsul, prosa sebelumnya dan detik yang sudah diliputi. Ia memeriksa identiti, urutan, cabang, sumber dan hash. Jangan menyalin hash contoh atau mengisi kapsul secara tekaan. Pindahan chat membawa: arahan tugas semasa, kontrak adegan, kapsul sebelumnya, manifest sumber, titik semak dan keputusan editorial yang belum selesai. Fail dinamik disimpan di luar chat.

`cantum-segmen` menyekat campuran bab/adegan/kontrak/snapshot, indeks hilang, detik bertindih, penamat awal dan kapsul tidak bersambung. Untuk prosa sebenar, gabungan detik mesti sama dengan keseluruhan peta kontrak. Hasil gabungan masih DRAF; pemeriksaan peralihan dan bahasa perlu diselesaikan sebelum kelulusan.

Titik semak hanya bergerak daripada MENUNGGU_RESPONS kepada RESPONS_DIIMPORT. ID yang sama tidak boleh ditukar kepada konteks lain. Respons terputus tidak menaikkan titik semak. Jika sumber berubah selepas arahan dihantar, import ditolak: sediakan pakej dan ID baharu, semak semula hasil yang terjejas.

## 5. Mengaktifkan keadaan awal

Fail keadaan kosong tidak dianggap bukti bahawa cerita telah bersedia. Semak `ASAS_KEADAAN.yaml`, jam induk, pengetahuan, watak, hubungan, suara, jalinan dan keputusan editorial. Senarai kosong boleh disahkan sebagai keadaan awal yang sengaja kosong; ia tidak bermaksud AI mengetahui segala fakta.

Pengarang/pentadbir yang dipercayai perlu menyediakan kunci. Contoh ini dijalankan secara interaktif oleh manusia:

```bash
python 11_ALAT/alat_pengarang.py cipta-kunci --peribadi ../kunci_pengarang/author.pem --awam ../kunci_pengarang/awam.json --penyemak Nazri
```

Kunci peribadi disulitkan dengan frasa laluan dan mesti berada di luar projek. Pentadbir memasukkan **kunci awam sahaja** ke `00_KAWALAN/KUNCI_KELULUSAN.yaml`; rekod keluaran awam mempunyai struktur `kunci` yang diperlukan. Jangan menggantikan kunci lama secara sembarangan kerana artifak sejarah bergantung pada kepercayaan kunci itu.

Sediakan skop selepas menyemak keadaan awal. Tarikh berikut menunjukkan bentuk arahan; sahkan masa mula projek sebelum digunakan:

```bash
python sistem_pengarang.py v16 skop-asas --masa 1996-02-28T00:00:00+08:00 --keluaran 09_REKOD/LAPORAN_PELAKSANAAN/skop-asas.yaml
python 11_ALAT/alat_pengarang.py tandatangan --peribadi ../kunci_pengarang/author.pem --id-kunci ID-KUNCI-SEBENAR --penyemak Nazri --skop 09_REKOD/LAPORAN_PELAKSANAAN/skop-asas.yaml --keluaran 09_REKOD/LAPORAN_PELAKSANAAN/lulus-asas.yaml
python sistem_pengarang.py v16 mulakan-asas --masa 1996-02-28T00:00:00+08:00 --kelulusan 09_REKOD/LAPORAN_PELAKSANAAN/lulus-asas.yaml
```

Skop memaparkan semua keadaan yang hendak dijadikan asas. Pengarang menaip pengesahan bagi hash skop yang ditunjukkan. Kelulusan sah satu jam dan sekali guna. Mengubah skop, sumber atau identiti selepas kelulusan menyebabkan penolakan. Pengaktifan tidak mengesahkan semula kunci artifak warisan secara automatik.

## 6. Kelulusan artifak

1. Semak draf, keputusan belum selesai dan ketidakpastian. Selesaikan atau pulangkan isu kepada pengarang; jangan memadamkannya semata-mata untuk lulus.
2. `ubah-status-artifak serahkan` memindahkan draf ke DALAM_SEMAKAN dan mengeluarkan resit.
3. `v16 semak-artifak` mengira laporan struktur daripada versi semasa.
4. `v16 skop-kunci` menyediakan sumber, versi, sasaran dan laporan yang akan diluluskan.
5. Pengarang menandatangani skop dengan alat pengarang.
6. `luluskan` mengesahkan tandatangan, sumber dan laporan; menulis artifak, kunci dan lejar penggunaan dalam satu transaksi.

```bash
python sistem_pengarang.py ubah-status-artifak serahkan 07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN/PLOT-001__v001.yaml --pelaku Nazri --resit 09_REKOD/LAPORAN_PELAKSANAAN/serah-plot.yaml
python sistem_pengarang.py v16 semak-artifak 07_ARTIFAK/10_DALAM_SEMAKAN/PLOT-001__v001.yaml --keluaran 09_REKOD/LAPORAN_PELAKSANAAN/semak-plot.yaml
python sistem_pengarang.py v16 skop-kunci 07_ARTIFAK/10_DALAM_SEMAKAN/PLOT-001__v001.yaml --laporan 09_REKOD/LAPORAN_PELAKSANAAN/semak-plot.yaml --penyemak Nazri --keluaran 09_REKOD/LAPORAN_PELAKSANAAN/skop-plot.yaml
```

Tandatangani `skop-plot.yaml` dengan cara yang sama seperti skop asas, kemudian:

```bash
python sistem_pengarang.py luluskan 07_ARTIFAK/10_DALAM_SEMAKAN/PLOT-001__v001.yaml --penyemak Nazri --laporan-pengesah 09_REKOD/LAPORAN_PELAKSANAAN/semak-plot.yaml --rekod-kelulusan 09_REKOD/LAPORAN_PELAKSANAAN/lulus-plot.yaml
```

Nama fail contoh perlu digantikan dengan keluaran sebenar. LULUS struktur tidak mengesahkan mutu sastera. Kunci bertandatangan membuktikan kelulusan versi dan skop, bukan kebenaran semua ayat.

## 7. Perubahan keadaan dan pemulihan

Kelulusan plot/prosa tidak mengubah keadaan secara senyap. Sediakan peristiwa DICADANGKAN dengan masa, artifak sumber terkunci, sebab serta perubahan `sebelum`/`selepas`. Daftarkan dengan `v16 daftar-peristiwa`. Spesifikasi transaksi menyenaraikan hash asas setiap fail sasaran. Jalankan `urus_niaga --simulasi`, hasilkan `v16 skop-transaksi`, dapatkan tandatangan dan jalankan `urus_niaga --laksanakan --token-kelulusan FAIL`.

Hanya medan keadaan dalam `SASARAN_TRANSAKSI_V16.yaml` boleh ditulis. Kod, enjin, kawalan, kunci dan kanun mentah tidak menjadi sasaran transaksi keadaan. Peristiwa tanpa sumber, skop berbeza, hash asas lapuk atau kelulusan terpakai ditolak. Peristiwa kanun disusun mengikut masa; pembetulan ke masa lalu memerlukan migrasi/cabang yang dirancang, bukan transaksi mundur senyap.

Jurnal menulis rekod sebelum perubahan. Selepas proses terhenti, pembacaan seterusnya melalui enjin memulihkan semua fail kepada keadaan sebelum atau selepas transaksi. Semak secara nyata dengan:

```bash
python sistem_pengarang.py v16 pulihkan
python sistem_pengarang.py v16 bina-semula
```

`bina-semula` mengesahkan bukti asas/peristiwa, memainkan semula perubahan dan membandingkan hasil dengan fail semasa; ia tidak menindih fail. Imbas kembali menggunakan sejarah yang tersedia. Jika adegan mendahului asas, enjin meminta asas sejarah yang sesuai.

Kunci proses hanya meliputi proses yang menggunakan enjin. Editor luar yang menulis terus tanpa kunci, kerosakan cakera, kehilangan kedua-dua salinan dan rangkaian fail teragih tidak dilindungi oleh ujian ini. Kekalkan sandaran versi projek.

## 8. Pengasingan kuasa

Jika AI diberi akses sistem fail, jalankannya dengan akaun/proses yang hanya boleh membaca kod, enjin, kawalan dan kanun terkunci. Hadkan penulisan kepada direktori kerja/draf. Jalankan pemuktamadan melalui proses dipercayai yang memegang akses lejar/keadaan. Alat tandatangan dan kunci peribadi hanya untuk pengarang; jangan berikannya kepada proses AI.

Pakej ini **tidak memasang akaun OS, ACL atau perkhidmatan pemuktamadan** pada komputer pengguna. Tanpa pengasingan tersebut, proses dengan hak menulis kod/trust store boleh memintas kawalan. Dakwaan “AI mustahil mengubah apa-apa” tidak berasas walaupun tandatangan telah ditambah.

## 9. Bahasa dan dialek

Saringan bahasa membezakan naratif daripada dialog/petikan terlindung dan menandakan beberapa pola ejaan/imbuhan. Ia tidak menyunting secara automatik dan tidak mendakwa pengesahan menyeluruh Kamus Dewan. Semak pilihan perkataan dengan DBP/PRPM apabila perlu. Dialek daerah, register umur dan kepekatan dialog memerlukan semakan penutur yang sesuai. Profil dialek dipilih tepat; tiada muatan semua negeri.

## 10. Migrasi, ujian dan perkara belum dibuktikan

Asal v1.5.1 tidak ditindih. Pembetulan dua nota tarikh mengikut takwim semasa direkodkan dalam `MIGRASI_V16.yaml`. Skor cerita tidak diubah. Pautan arkib yang mempunyai sasaran dibetulkan; sasaran sejarah yang tidak dibekalkan dilabelkan, bukan dicipta.

Artifak warisan yang hanya mempunyai hash tanpa bukti kelulusan baharu tidak diterima sebagai sumber terkunci v1.6. Salin ke draf versi baharu, semak kandungan/asal usul dan lalui kelulusan pengarang. Dua spesifikasi transaksi sejarah yang mempunyai alias YAML kekal sebagai rekod sejarah; bina spesifikasi v1.6 baharu untuk pelaksanaan. Nama fail lama dikekalkan.

Ujian regresi menggunakan data neutral, kunci sementara, gangguan proses dan transaksi sebenar dalam salinan sementara. Rentetan 60 peristiwa menguji pembinaan semula keadaan; ia **bukan 60 adegan yang ditulis oleh LLM**. Ujian mutu panjang dengan model sebenar, ketepatan semua rujukan, semakan penutur jati dan semua platform OS belum selesai. Gunakan matriks rintis model yang disertakan sebelum menganggap enjin sesuai bagi novel panjang.

ID cabang pada pakej ialah penanda asal usul. Ia tidak menyediakan pangkalan keadaan berasingan secara automatik. Gunakan salinan projek berasingan bagi cabang kanun alternatif; semak penggabungan secara nyata sebelum pemuktamadan.
