# Laporan Ujian Enjin v1.5 — Nazri × Naimah

Tarikh: 28 Nov 2026. Tujuan: uji enjin dengan peraturan intim baharu (arahan pengarang 28 Nov 2026).

## Apa yang diuji

| Ujian | Laluan | Keputusan |
|---|---|---|
| Bina pakej konteks adegan intim | `/rintis.percubaan` + `adegan_ialah_intim` | SEDIA — 36 sumber, 10,022 perkataan, 0 sumber tidak diketahui |
| Susun arahan penulisan | — | 1,792 baris; 7 peraturan intim baharu hadir |
| Import respons + had 800 perkataan | — | 770 / 800 perkataan |
| Semak bahasa | — | LULUS |
| Audit mutu segmen | `SEGMEN_PROSA` | LULUS (4/4) |
| Gerbang kelayakan intim | `LALUAN-KEINTIMAN-ADEGAN` | LULUS (8/8) |
| Audit sistem + ujian | — | 43/43, 182/182 |

## Peraturan intim baharu — di mana ia kini hidup

1. `01_PROJEK/KONTRAK_NARATIF.yaml` → `peraturan_adegan_intim_tambahan`, `peraturan_deria_ruang`, `sudut_pandangan_model`
2. `03_GAYA/BATAS_GAYA_ADEGAN_INTIM.yaml` → `ketetapan_intim_pengarang_2026_11_28`
3. `00_KAWALAN/DAFTAR_LALUAN.yaml` → `LALUAN-RINTIS-PERCUBAAN.masukan_bersyarat` kini menarik 10 fail kraf intim apabila `adegan_ialah_intim: true`
4. `01_PROJEK/KEPUTUSAN_PENGARANG.yaml` → DISEMBER-INTIM-004, DISEMBER-ENJIN-005

## Penemuan — status selepas keputusan pengarang 28 Nov 2026

1. **Umur — SELESAI.** Had dewasa ialah **18 tahun untuk semua tema**, termasuk hubungan sedarah konsensual (DISEMBER-UMUR-006). Angka 21 dibetulkan dalam `KONTRAK_KANDUNGAN.yaml`, `DAFTAR_LALUAN.yaml`, `skema_rancangan_adegan_intim.yaml`, `DEWASA_01`, `PANDUAN_INDUK`, `BACA_DAHULU.md` dan `SPESIFIKASI_PERMULAAN_v1.5.md`.
2. **Panjang bab — SELESAI.** Unit ialah **3,200 patah perkataan** minimum (sasaran 4,000, maksimum 6,000); "ayat" dalam arahan pengarang merujuk unit yang sama (DISEMBER-PANJANG-007).
3. **Laluan keintiman terlalu berat — SELESAI.** Punca sebenar ialah `PANDUAN_LOKASI.yaml` (147,054 aksara) yang dimuat penuh. Ditambah `ringkasan_lokasi` + `pemilih_lalai` laluan. Pakej kini 119,163 aksara / 15,431 perkataan — SEDIA, tetapi masih hampir siling 120,000 dan menggugurkan 4 sumber.
4. **Fail kraf besar — SELESAI.** Mekanisme baharu (DISEMBER-KONTEKS-008):
   - `pemilih_lalai` pada laluan — pilihan lalai bila permintaan tidak menyatakan apa-apa.
   - `00_KAWALAN/INDEKS_TAJUK_KRAF_INTIM.md` — senarai tajuk + saiz setiap fail besar, untuk pemilihan tepat.
   - `konteks` kini mencetak **AMARAN** apabila sumber digugurkan, bukan senyap.
   - Tiga fail kini dimuat secara lalai: `formula-adegan-seks.md` 6,206 / `panduan-pakaian.md` 7,118 / `panduan-deria-ruang.md` 6,281 aksara.
5. **Bayi Naimah — TERBUKA.** Kanun menyebut Naimah pasca-bersalin dengan bayi, tetapi tiada nama/umur bayi dalam fail watak. Segmen ujian hanya menyebut "bayi".

## Fail baharu / diubah dalam pusingan ini

- `00_KAWALAN/INDEKS_TAJUK_KRAF_INTIM.md` (baharu)
- `11_ALAT/pembina_pakej_konteks.py` — sokongan `pemilih_lalai` + amaran
- `00_KAWALAN/DAFTAR_LALUAN.yaml` — `pemilih_lalai` pada 2 laluan
- `02_KANON/PANDUAN_LOKASI.yaml` — `ringkasan_lokasi` (20 lokasi)
- `08_PENGESAH/sahkan_sistem.py`, `10_UJIAN/jalankan_ujian.py` — awalan pelaksanaan dikecualikan daripada imbasan medan belum diputuskan


## Pecahan PANDUAN_LOKASI (28 Nov 2026, DISEMBER-LOKASI-009)

**Sebelum:** satu fail `02_KANON/PANDUAN_LOKASI.yaml`, 147,054 aksara, 20 lokasi. Setiap adegan terpaksa memuatkan keseluruhan buku atau digugurkan.

**Selepas:** 19 fail lokasi di bawah `02_KANON/PANDUAN_LOKASI/<ZON>/` — KAMPUNG (10), LONDON (7), BANDAR_JITRA (1), BANDAR (1). Indeks `02_KANON/PANDUAN_LOKASI.yaml` menyimpan `senarai_lokasi` sahaja.

- Kandungan setiap lokasi **tidak diubah** — disahkan sama dengan snapshot sebelum pecahan.
- **LOK-019** (lapuk, duplikat Rumah Maggie) diarkibkan ke `07_ARTIFAK/30_DIGANTI_ATAU_DITAMATKAN/LOK-019_LAPUK_190_HELAI.yaml`.
- **`skema_lokasi` dibetulkan.** Skema lama menyenaraikan 13 medan yang kosong dalam 20/20 rekod (`dimensi`, `permukaan`, `privasi`, `ringan`, `bunyi`, `bau`, `suhu`, `objek`, `kebolehcapaian`, `perjalanan_pautan`, `peralatan_zon`, `kuasa_air_titik`, `profil_akustik`). Skema baharu mengikut medan sebenar: `jenis`, `penerangan_fizikal`, `pintu_keluar`, `ruang_bersebelahan`, `ciri_sensori`, `akses`, `zon`, `tajuk`, `risiko`, `nota`.
- **Laluan:** `02_KANON/PANDUAN_LOKASI` ditambah sebagai masukan bersyarat (`lokasi_diperlukan`) pada lima laluan — RINTIS-PERCUBAAN, KEINTIMAN-ADEGAN, PERSEKITARAN-BUNYI, CUACA-PADA, KEINTIMAN-RUANG-INVENTORI.
- **Pemilih lalai direktori:** `pemilih_lalai` kini menyokong senarai fail untuk masukan direktori. Lalai bagi direktori lokasi ialah **kosong** — enjin mencetak AMARAN `TIADA_ANAK_DIPILIH_LALAI` dan memberitahu penulis menamakan lokasi, bukan memuatkan 147K secara senyap.
- **Kesan pada pakej rintis s01:** indeks 5,967 aksara (dulu 147,054) + LOK-009 6,399 aksara. Jumlah pakej 90,760 aksara.
- **Perhatian:** 9 daripada 19 fail melebihi 8,000 aksara (terbesar LOK-018, 11,234). Untuk lokasi ini, namakan medan yang diperlukan melalui `yaml_laluan`; jika tidak, fail dimuat penuh dengan amaran saiz.
