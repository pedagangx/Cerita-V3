> Rekod sejarah sebelum v1.6. Keputusan aktif ialah `09_REKOD/LAPORAN_UJIAN.yaml`; nota keluaran semasa ialah [NOTA_KELUARAN_v1.6.md](07_ARTIFAK/30_DIGANTI_ATAU_DITAMATKAN/ORFANI_2026-12-11/akar_enjin/NOTA_KELUARAN_v1.6.md).

# Rekod pembinaan dan ujian

## VA003 — 12 Disember 2026

Prinsip "satu fakta, satu rumah" jadi undang-undang enjin. KANUN_ILMU, KANUN_HUBUNGAN dan
ATURAN_ADEGAN dibina; lima fail digabung; signature, sponsor dan tangga watak pindah ke
dosier; induk watak jadi cermin. Sweep membuang rujukan bab dan kod generasi daripada
kanun: 42 fail kanun dan lokasi, 0 gagal.

Temuan struktur: `fungsi_naratif.jalan_cerita` bersarang sehingga 14 lapis dalam 22 lokasi,
269 lapis kosong. Semua diratakan kepada satu lapis.

Jujur: audit wakil 66 fail menghasilkan laporan penuh di
`09_REKOD/AUDIT-VENICE/LAPORAN-VA003-WAKIL.md`; 16 amaran ID dalam dokumen semakan belum
disemak; 4.7 tertunda.

## Semakan Bab 2 — 28 November 2026

Laluan rintis boleh memuatkan rujukan projek dengan pilihan `rintis_berpandukan_projek` dan profil Kedah dengan pilihan `dialog_dialek_kedah`. Permintaan bagi Bab 2 menentukan medan atau tajuk yang diperlukan. Pemilihan petikan kini mengesan tajuk yang hilang walaupun tajuk lain dalam permintaan yang sama wujud. Pemilih yang menggunakan nama medan terdahulu boleh dipadankan dengan nama medan semasa.

Tiga ujian tambahan memeriksa istilah pada arahan sebenar, penolakan tajuk yang hilang dan keserasian pemilih medan terdahulu. Lima segmen Bab 2 melalui pembinaan arahan, pengimportan respons dan semakan bahasa sebelum dicantumkan. [Semakan Bab 2](07_ARTIFAK/30_DIGANTI_ATAU_DITAMATKAN/ARKIB_CERITA_LAMA_2026-11-28/rintis_bab-02/SEMAKAN_BAB_02.md) · [Keputusan ujian fungsi](09_REKOD/LAPORAN_UJIAN.yaml).

## Versi 1.5.0 — 27 November 2026

Edisi bahasa Melayu ini dibina daripada arkib versi 1.4. Ujian pada Windows meliputi 43 semakan struktur dan 179 ujian fungsi, termasuk ujian bagi masukan yang sepatutnya ditolak. Panduan induk, arahan baris perintah, kontrak respons dan contoh rintis menggunakan nama dalam versi 1.5. Contoh pakej konteks serta arahan rintis dijana semula supaya sepadan dengan skema baharu.

## Rekod versi 1.4.0 — 19 September 2026, UTC

Profil luaran manual menetapkan 800 patah perkataan untuk seluruh respons dan menyasarkan 680 patah perkataan bagi prosa. Rekod binaan pada tarikh tersebut melaporkan **238 fail sistem tetap berdaftar**, **0 fail tanpa proses pengguna**, **43 semakan struktur lulus**, **0 amaran**, **0 kegagalan** dan **177 ujian fungsi serta ujian penolakan lulus**. Semakan kesediaan rintis bagi profil 800 perkataan turut lulus.

Dalam rintis sejarah, permintaan menghasilkan pakej konteks dan arahan untuk penyedia luaran. Respons contoh diimport sebagai segmen prosa, kemudian melalui semakan bahasa, audit mutu, percantuman dan penyerahan serta pemulangan draf. Keseluruhan respons berjumlah 213 daripada 800 patah perkataan. Pakej konteks berstatus SEDIA. Audit konteks, semakan bahasa selepas perubahan status dan semakan bukti melalui nilai cincangan semuanya lulus. Segmen terakhir membentuk satu draf prosa. Peralihan draf kepada semakan dan kembali kepada draf menghasilkan dua resit yang mempunyai nilai cincangan. Audit sistem selepas rekod pelaksanaan diwujudkan turut lulus.

### Kes penolakan dan integriti dalam rekod versi 1.4

- Respons yang melebihi 800 patah perkataan serta respons tanpa penanda atau pembalut yang diperlukan ditolak.
- Masukan yang sama menghasilkan nilai cincangan konteks yang sama. Butiran laluan dan nilai cincangan sumber disertakan dalam pakej.
- Penyesuai menolak permintaan tanpa perakuan positif tentang dasar penyedia. Ketiadaan perakuan manusia menghasilkan status DISEKAT.
- Bukti yang tidak sepadan selepas perubahan subjek menghasilkan status GAGAL. Laporan tanpa tandatangan atau nilai cincangan semasa tidak boleh digunakan untuk meluluskan artifak. Pengubahan artifak yang telah dikunci menyebabkan semakan integriti gagal.
- Peralihan status yang tidak sah ditolak. Pertindihan nama resit dikesan sebelum sebarang artifak dipindahkan.
- Perubahan keadaan dengan nilai cincangan asas yang salah atau tanpa token kelulusan tidak boleh dimuktamadkan. Konteks yang terlalu panjang tidak dipotong secara senyap. Simpanan khas hanya boleh diakses atas permintaan nyata pengguna.

### Mengulangi pemeriksaan

```
python sistem_pengarang.py audit
python sistem_pengarang.py uji
python sistem_pengarang.py semak-rintis
```

Rekod versi 1.4 mengelaskan binaan ketika itu sebagai calon keluaran untuk rintis pertukaran fail dengan penyedia model. Penyusunan novel lengkap memerlukan kanon projek serta prosa yang telah melalui keseluruhan proses kelulusan dan penguncian.
