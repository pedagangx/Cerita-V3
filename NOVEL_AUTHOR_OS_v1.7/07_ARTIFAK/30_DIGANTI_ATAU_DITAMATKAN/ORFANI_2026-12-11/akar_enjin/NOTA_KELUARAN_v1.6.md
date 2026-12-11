# Nota keluaran dan semakan v1.6.0

**Tarikh: 6 Disember 2026. Asas: NOVEL_AUTHOR_OS_v1.5.1.zip.**

Pembetulan tertumpu pada 23 dapatan audit: sekatan sebelum penjanaan, jenis keluaran, integriti sumber, kuasa pengarang, transaksi, kesinambungan, bahasa dan capaian rujukan. Keluaran ini ialah pakej kod, konfigurasi dan panduan yang boleh diuji secara setempat. Sambungan API serta akaun OS pengguna belum dikonfigurasi.

## Perubahan utama

| Bidang | Perubahan yang disiapkan |
|---|---|
| Pintu masuk | Syarat laluan/penyedia dijalankan sebelum konteks, arahan dan import; laluan tidak dikenali atau tidak disokong disekat |
| Pembacaan | Enam profil tugas; fail entiti, dialek, versi artifak dan petikan dipilih tepat; manifest sebab/hash/bajet |
| Jenis keluaran | Lima kontrak bertip; ID dan urutan diperiksa; plot tidak ditukar menjadi prosa |
| Konteks | Hash sumber/kawalan/permintaan; pakej dibina semula untuk mengesan pakej yang diubah dan dihash semula |
| Kelulusan | Ed25519, identiti, projek, skop tepat, tamat tempoh dan sekali guna; laporan struktur dikira semula |
| Transaksi | Senarai medan keadaan yang dibenarkan; kunci proses dan jurnal pemulihan; skop peristiwa serta masa terikat pada kelulusan |
| Kesinambungan | Titik semak tidak boleh ditukar identiti; kapsul sumber sebenar; detik, snapshot dan segmen diperiksa semasa penggabungan |
| Ingatan | Asas bertandatangan, lejar peristiwa, pembinaan semula keadaan sejarah; pengetahuan ditapis mengikut POV dan masa |
| Bahasa | Saringan pola baku dengan sumber; dialog dilindungi; tiada dakwaan pengesahan DBP menyeluruh |
| Dokumentasi | Nota tarikh dibetulkan berdasarkan kanon semasa; pautan arkib dibetulkan atau dilabel hilang; sejarah dikekalkan |

## Bukti pengujian

Laporan sebenar berada dalam `09_REKOD/LAPORAN_REGRESI_V16.json`, `LAPORAN_KELUARAN_V16.json` dan `LAPORAN_STRUKTUR_WARISAN.yaml`. `LAPORAN_UJIAN.yaml` merangkum keputusan, termasuk status penilaian model. Jangan menggunakan laporan v1.5.1 sebagai bukti bahawa kod v1.6 telah diuji.

Regresi meliputi kelulusan sah dan palsu, sumber lapuk, jenis data salah, respons terputus, kelima-lima keluaran, proses serentak, lapan titik gangguan transaksi, rentetan 60 peristiwa serta semakan sejarah. Kunci dalam ujian hanya sementara; ia tidak mengesahkan apa-apa cerita pengguna. Semakan struktur warisan dikekalkan sebagai kumpulan berasingan; 32 ujian pelaksanaan v1.5 yang bergantung pada kelakuan lama diganti oleh regresi v1.6, bukan dikira lulus secara automatik.

## Kecekapan yang diukur

Permintaan rintis neutral yang sama menghasilkan:

| Ukuran | v1.5.1 | v1.6.0 |
|---|---:|---:|
| Sumber dalam konteks | 12 | 7 |
| Aksara sumber | 35,258 | 18,764 |
| Aksara arahan akhir | 40,162 | 22,479 |

Arahan akhir berkurang **44.03%** dalam satu kes ini. Ini ukuran aksara, bukan token, kos API atau mutu novel. Masa setempat satu larian ialah 0.1971 saat dan 0.2774 saat: pemeriksaan tambahan mempunyai kos, walaupun konteks model lebih kecil. Lihat `BENCHMARK_KONTEKS_V16.json`. Jangan menganggap semua jenis tugas mendapat pengurangan yang sama.

Cache penghurai dibatasi kepada 8 MiB bait sumber/64 entri, membaca hash kandungan sebenar setiap kali dan memulangkan salinan bebas. Ia tidak bergantung pada masa fail sahaja. Saiz objek dalam memori boleh lebih besar daripada saiz bait sumber tersebut.

## Batas dan status yang jujur

1. **F21 belum ditutup pada bahagian penilaian model langsung.** Kod regresi dan rancangan rintis tersedia, tetapi tiada bukti LLM mengekalkan kanun sepanjang novel sebenar. Rentetan 60 peristiwa ialah ujian keadaan deterministik.
2. **F03/F04 memerlukan pengasingan kuasa semasa pemasangan.** Tandatangan dan sekatan transaksi telah dilaksanakan; proses AI yang mempunyai hak mengubah kod/kunci awam masih boleh memintas perisian. Akaun OS/ACL tidak dipasang oleh pakej ini.
3. **F18/F23 mempunyai skop terhad.** Saringan bahasa bukan penyunting DBP penuh. Lima kueri tajuk dalam gold set tidak membuktikan ketepatan semantik ribuan rujukan. Provenans katalog tidak bermaksud sumber telah disahkan secara bebas.
4. **F19 disekat secara sengaja sehingga pengaktifan.** Keadaan awal dan kunci sebenar memerlukan semakan pengarang. Tiada persetujuan pengguna dicipta. Artifak warisan perlu melalui migrasi kelulusan.
5. Linux/Python 3.12 digunakan dalam ujian. Windows, macOS, storan rangkaian, kuasa terputus fizikal dan kerosakan perkakasan belum diuji.

Baca [PANDUAN_PENGGUNAAN_v1.6.md](PANDUAN_PENGGUNAAN_v1.6.md) sebelum penggunaan kanun. Rancangan ujian model berada dalam [PENILAIAN_MODEL_V16.md](../../../../10_UJIAN/PENILAIAN_MODEL_V16.md).

## Rujukan teknik

- [Dokumentasi Ed25519, cryptography](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/ed25519/)
- [Python: fsync](https://docs.python.org/3/library/os.html#os.fsync)
- [Pedoman ejaan DBP](https://eseminar.dbp.gov.my/dokumen/ejaan.pdf)
- [PRPM](https://prpm.dbp.gov.my/)

Rujukan ini menyokong reka bentuk dan saringan terhad. Keputusan ujian kod dilaporkan berasingan daripada dakwaan sumber.
