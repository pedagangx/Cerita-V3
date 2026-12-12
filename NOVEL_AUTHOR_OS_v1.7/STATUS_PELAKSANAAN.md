# Status pelaksanaan — v1.7.0

Keluaran: v1.7.0, 12 Disember 2026. Pintu masuk: [BACA_DAHULU.md](BACA_DAHULU.md).

Keadaan projek: **PENYEDIAAN**, bukan penghasilan. Kanun dibina semula; prosa generasi lama
diarkib dan akan ditulis semula. JAM_INDUK `1996-04-28T05:30+08:00`, hari 1.

## Belum selesai (VA003)

- Audit wakil: 66 fail diprofil; pembetulan rujukan dibuat. 16 amaran ID dalam dokumen
  semakan belum disemak satu-satu.
- 4.7 KANUN_KELUARGA_DAN_NASAB tertunda kerana bergantung audit penuh.
- Enam kotak keputusan pengarang dalam 09_REKOD/AUDIT-VENICE/PILIHAN-VA003.md.

## Selesai

WP0–WP10, C1–C9, V1–V3, audit silang, A1–A32, B1–B19, F1–F11, G0–G14.

| Semakan | Hasil |
|---|---|
| Invarian | 14/14 |
| Guard (semua dijalankan) | 31 lulus, 0 gagal |
| Pengesah sistem | 49 lulus, 0 gagal |
| Pautan tempatan | 0 rosak |
| Ujian baharu (gagal-dahulu) | satu_rumah, dosier_bersih, status_berfasa, ilmu_seragam, induk_cermin, rujukan_id |
| Daftar fail | 0 yatim |

## Tiga pembaikan besar

**Penapis pengetahuan lumpuh.** `masa_lerai` memotong mengikut panjang format, bukan teks;
ketiga-tiga format gagal, jadi setiap fakta masa depan sentiasa dianggap diketahui.
Kini 0 fakta pada 1 Mac, 2 fakta pada 1 Jun untuk Rozita.

**Lejar keputusan pernah susut** 148,370 → 7,773 bait. Dipulihkan daripada `aa7bf48`;
138 entri ke arkib, 12 kekal aktif.

**Takwim bercanggah dengan dosier** untuk hari jadi. Kini dijana daripada dosier.

## Batas

- `PENILAIAN_MODEL` BELUM_DIJALANKAN — protokol menghalang perubahan status tanpa respons model.
- `ASAS_KEADAAN` belum ditandatangan; pengesah melaporkan amaran.
- `seragam_lokasi` pukal DIBEKUKAN.
- Set emas mutu BELUM_DIISI; menunggu pengarang.
- Ramadan 1996 SAH bermula ~19 Januari (bukan Julai; Julai 1996 tiada Ramadan). Ramadan 1416 bermula Jan 1996, Syawal ~18 Feb. Rujuk TAKWIM_KRONOLOGI. Ramadan berikutnya ~8 Jan 1997.
- Rename lokasi §3/§4 belum.

Keputusan ujian: `09_REKOD/LAPORAN_UJIAN.yaml`.
