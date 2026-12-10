# Panduan induk Sistem Pengarang Novel

Gunakan panduan ini untuk memilih laluan kerja, menyediakan bahan bagi model dan mengesahkan hasil. Keluaran aktif ialah v1.6.0. `PROFIL_BACAAN_TUGAS_V16.yaml` menentukan fail bagi enam laluan penjanaan yang disokong. Spesifikasi 1.3–1.5 ialah rekod sejarah.

## 1. Keutamaan sumber

Ikut arahan semasa pengguna, kemudian kontrak projek yang diluluskan, kanon yang dikunci, keadaan yang diperoleh daripada kanon dan peristiwa, panduan gaya, bahan rujukan dan akhirnya kaedah anggaran enjin. Jika sumber bercanggah, rekodkan butir percanggahan dan minta keputusan pengarang. Tandakan status setiap fakta sama ada telah dimuktamadkan, diterbitkan daripada rekod lain, dicadangkan atau masih belum diketahui.

## 2. Urutan kerja

1. Cari pencetus dalam `INDEKS_PENCETUS.yaml` dan buka laluan yang sepadan dalam `DAFTAR_LALUAN.yaml`.
2. Semak semua syarat wajib sebelum memuatkan rujukan tambahan atau membina pilihan kreatif.
3. Gunakan profil tugas v1.6 untuk senarai wajib. Pilih fail watak/lokasi, versi artifak, dialek dan ID petikan yang tepat. Jangan muatkan seluruh direktori. Semak manifest dan sumber yang digugurkan sebelum menulis.
4. Sediakan pakej konteks. Rekodkan sumber, keadaan pada waktu cerita, unit ukuran dan had keluaran.
5. Jalankan enjin yang dinamakan. Hasilkan artifak mengikut skema dan catat cadangan perubahan keadaan secara berasingan.
6. Jalankan pengesah bagi laluan tersebut. Keputusan `GAGAL` menghalang kelulusan. Keputusan `AMARAN` memerlukan keputusan pengarang yang direkodkan.
7. Simpan hasil baharu di `07_ARTIFAK/00_DRAF_BELUM_DILULUSKAN` dan tunggu kelulusan manusia.
8. Selepas kelulusan, rekodkan peristiwa serta perubahan keadaan dalam satu urus niaga. Sediakan rekod penguncian dan tandakan bahan bergantung yang perlu disemak semula.

## 3. Pemilihan konteks

Hadkan bahan bacaan kepada tugas semasa. Fakta yang belum diketahui kekal terbuka sehingga ada bukti atau keputusan pengarang. Bahan rujukan memperincikan latar dan meningkatkan ketepatan penceritaan. Apabila rujukan bercanggah dengan kanon atau kontrak kandungan, ikut keutamaan sumber.

Simpanan khas pengguna dikecualikan daripada carian, pengindeksan dan ringkasan biasa. Akses memerlukan arahan `/arkib.buka` bersama ID dokumen tertentu dalam permintaan semasa.

## 4. Keadaan dan masa cerita

Hitung umur daripada tarikh lahir dan waktu adegan mengikut jam induk. Setiap adegan mempunyai waktu mula dan tamat, tempoh, lokasi, sudut pandangan dan saluran yang membolehkan maklumat diketahui. Rekodkan peristiwa yang mengubah dunia cerita, tindakan watak, hubungan, ekonomi, pengetahuan, pakaian, keadaan tubuh, motif atau jalinan cerita. Watak di luar sudut pandangan turut mempunyai niat, kegiatan dan tempoh tindakan sendiri.

## 5. Kemunasabahan tindakan watak

Pertimbangkan kepercayaan, hasrat dan niat watak bersama-sama sumber, tekanan, hubungan, keadaan ekonomi, tubuh serta pengetahuannya. Gunakan skor kemunasabahan untuk mengenal pasti tindakan yang kurang meyakinkan. Tambah persediaan cerita atau ubah tindakan apabila perlu. Tindakan yang bercanggah dengan kebiasaan watak masih boleh diterima jika ada pencetus, pengorbanan dan akibat yang dapat diikuti oleh pembaca.

## 6. Syarat adegan intim dewasa

Periksa umur setiap watak pada waktu adegan, keupayaan membuat keputusan, persetujuan aktif bagi kegiatan tertentu dan kebebasan menarik balik persetujuan. Tolak paksaan, ugutan, eksploitasi kuasa dan kategori yang dilarang. Patuhi had mutlak. Apabila brek mencapai 4 atau lebih, atau terdapat isyarat berhenti, hentikan tindakan, pastikan keadaan watak dan kurangkan keamatan mengikut keperluan.

Had dewasa projek ialah **18 tahun**, tanpa pengecualian tema. Panduan induk versi terdahulu menyebut **21 tahun**; angka itu tidak lagi terpakai (keputusan pengarang 28 Nov 2026, DISEMBER-UMUR-006). Tiada tema — termasuk hubungan sedarah konsensual — memerlukan 21 tahun. Bezakan dorongan, respons tubuh, keinginan dan persetujuan. Diam atau reaksi fisiologi tidak membuktikan persetujuan.

Bagi setiap detik, semak kedudukan tubuh, ruang dan kebolehlaksanaan peralihan. Selepas adegan, rekodkan kesan emosi, perubahan hubungan, keadaan tubuh dan pakaian, risiko, pengetahuan baharu dan kesan jangka panjang.

## 7. Penggunaan formula

Rujuk `DAFTAR_FORMULA.yaml` untuk julat skor, wajaran, tafsiran dan peraturan bagi setiap formula. Gunakan skor untuk menyusun pilihan dan mengenal pasti kelemahan. Setiap adegan intim utama memerlukan fungsi dramatik, perubahan yang berkekalan, kaitan dengan petunjuk terdahulu dan akibat yang dapat dijejaki. Semua syarat kelayakan dan kelulusan pengarang tetap terpakai.

## 8. Kitar hayat dan penguncian

Artifak bermula sebagai draf. Draf boleh diserahkan untuk semakan dan dipulangkan. Artifak dalam semakan boleh ditolak atau diluluskan dan dikunci. Artifak yang ditolak boleh dibuka semula sebagai draf. Versi yang sudah diganti kekal tersedia untuk audit. Rekodkan pelaku, sebab dan resit bernilai cincangan bagi setiap peralihan. Rekod penguncian mengandungi ID dokumen, versi, nilai cincangan, penyemak, waktu dan senarai kebergantungan. Pembetulan pada versi terkunci memerlukan versi baharu.

## 9. Syarat menyelesaikan tugas

Sertakan metadata, asal usul, gambaran masukan, perkara yang belum pasti, laporan pengesah, cadangan perubahan keadaan, keputusan tertangguh dan zon penyimpanan. Daftarkan setiap fail sistem statik bersama kegunaan atau fail yang membacanya. Pastikan hasil yang dijana semasa pelaksanaan mempunyai pengenal tersendiri dan dapat ditelusuri melalui rekod sumber, rekod pelaksanaan atau rekod kitar hayat.

## 10. Bahasa dan dialog Malaysia

Pencerita menggunakan bahasa Melayu baku. Sebelum menulis dialog, tentukan penutur, pendengar, hubungan, tujuan ujaran, latar daerah dan bahasa yang dikuasai. Bina susunan ayat dan irama percakapan sebelum memilih penanda dialek. Negeri digunakan sebagai indeks. Biografi dan daerah sebenar watak membantu menentukan pertuturan. Pada kepekatan dialek 3 hingga 5, dapatkan semakan penutur jati. Jalankan pengesah bahasa dan dialog sebelum mengemukakan prosa untuk kelulusan.

## 11. Suara, ruang dan cuaca

Tentukan cap masa, zon waktu dan lokasi sebelum memilih musim, fasa cahaya matahari dan keadaan cuaca. Jejaki kesan hujan, angin dan cahaya pada permukaan, pakaian, perjalanan, pergerakan dan bunyi. Rekodkan suara asal watak, perubahan suara, jarak pendengar, bunyi latar dan kesan yang masih tinggal. Bezakan anggaran iklim daripada pemerhatian cuaca sebenar. Tentukan ciri suara daripada sumber tentang watak tersebut.

## 12. Makna tersirat dan bahasa kiasan

Kenal pasti ujaran luaran, tujuan awam dan peribadi, emosi yang dirasai dan diperlihatkan, pengetahuan setiap watak serta tafsiran pembaca dan pendengar. Semak perubahan yang berlaku selepas setiap detik cerita. Pilih metafora dan kiasan yang serasi dengan sudut pandangan, kemudian rekodkan imejan yang telah digunakan. Pilih pemerian atau penceritaan langsung mengikut fungsi dan rentak adegan. Persetujuan yang diperlukan mesti dinyatakan dengan jelas.

## 13. Pengolahan adegan

E0 hingga E5 menandakan had keterperincian. Tentukan sepuluh paksi pengolahan secara berasingan. Keamatan boleh meningkat, bertahan, menurun, berhenti atau disambung semula. Pencerita juga boleh beralih daripada sesuatu detik atau meredakan adegan. Jejaki keadaan suara, peralatan dan ruang. Penggunaan peralatan memerlukan maklumat asal usul, keadaan, kebersihan, kebenaran, persetujuan khusus dan pergerakan di lokasi. Utamakan isyarat berhenti, kesakitan, keraguan atau penarikan persetujuan.

## 14. Medan yang belum diputuskan

Sertakan soalan, pihak berkuasa membuat keputusan, medan sasaran dan laluan yang terhalang bagi setiap perkara yang masih wajib diselesaikan. Ikut kaedah dalam `PADANAN_MEDAN_BELUM_DIPUTUSKAN.yaml`. Tunggu keputusan bagi maklumat kanon yang belum disahkan.

## 15. Jenis artifak dan penyusunan manuskrip

Semak `DAFTAR_JENIS_ARTIFAK.yaml` sebelum menghasilkan plot, kontrak bab atau adegan, rancangan adegan intim, prosa, hasil penyuntingan atau manuskrip. Penyusun manuskrip hanya menerima draf prosa dengan status diluluskan dan dikunci serta rekod penguncian yang sah. Ia menetapkan urutan bab dan adegan secara tekal, memeriksa hubungan dalam graf naratif dan menjana nilai cincangan bagi hasilnya. Semak kekurangan dan kemutakhiran bukti sebelum menyediakan versi keluaran.

## 16. Model luaran dan had respons

Gunakan ID dan versi tepat untuk memilih sumber. Patuhi dasar penyedia model dan jangan simpan maklumat pengesahan akaun. Respons luaran bermula sebagai draf yang belum disahkan. Jalankan penghurai, semakan skema, semakan syarat dan semakan bahasa sebelum meminta kelulusan manusia. Had aktif ialah 800 patah perkataan bagi keseluruhan respons, termasuk metadata. Gunakan kapsul sambungan untuk meneruskan adegan yang dipecahkan kepada beberapa segmen. Profil aksara dan token mempunyai unit serta syaratnya sendiri.

## 17. Rekod konteks dan lebihan muatan

Bagi setiap pelaksanaan, senaraikan fail, versi, nilai cincangan, bahagian yang dipilih, bahan yang diketepikan, halangan dan ukuran konteks. Muatkan artifak mengikut ID serta versi. Jika bahan melebihi had, kurangkan lapisan pilihan mengikut dasar yang ditetapkan. Hentikan tugasan apabila bahan wajib masih tidak muat. Elakkan pemotongan senyap.

## 18. Pengesahan dan urus niaga

Periksa laluan laporan, nilai cincangan masukan, tandatangan laporan dan padanannya dengan subjek semasa. Pembetulan bahasa mesti mengekalkan plot, kanon dan bahagian dialog terkawal. Sahkan nilai cincangan asas, jalankan simulasi, periksa token kelulusan, catat urus niaga dan laksanakan perubahan yang diluluskan. Jika pelaksanaan terhenti, gunakan jurnal untuk memulihkan keadaan setakat yang dapat disahkan. Model luaran mengemukakan cadangan melalui draf.
