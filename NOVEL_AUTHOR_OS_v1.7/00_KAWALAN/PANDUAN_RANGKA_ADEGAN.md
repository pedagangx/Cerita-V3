# Panduan Rangka Adegan

Pengarang menulis rangka pendek. Enjin menterjemahkannya kepada permintaan konteks penuh.
Pengarang tidak perlu menghafal kod lokasi (`LOK-009`) atau nama bendera (`kraf_intim_dorongan`).

## Bentuk rangka

```yaml
bab: 1
tajuk: Kuih ke Rumah Naimah
watak: [Nazri, Naimah]
lokasi: Rumah Naimah
tujuan: Naimah mula bergantung pada Nazri; benih kebergantungan ditanam
skop: prosa
dialog: true
```

| Medan | Wajib | Maksud |
|---|---|---|
| `bab` | ya | Nombor bab. |
| `tajuk` | ya | Tajuk adegan. |
| `watak` | ya | Nama manusia seperti dalam kanun. Bukan kod. |
| `lokasi` | ya | Nama lokasi seperti dalam kanun. Bukan kod. |
| `tujuan` | ya | Apa adegan ini mesti lakukan — benang mana bergerak, hubungan mana berubah, benih mana ditanam. |
| `skop` | ya | `plot`, `plot-terperinci`, `prosa`, atau `intim`. |
| `dialog` | tidak | Ada dialog dalam adegan ini. |
| `fokus` | tidak | Senarai keperluan dalam bahasa manusia (lihat di bawah). |
| `segmen` | tidak | Indeks segmen dan senarai detik, jika adegan dipecah. |
| `rujukan_tambahan` | tidak | Tarik seksyen kraf tertentu bagi adegan ini. |
| `bendera_tambahan` | tidak | Timpa bendera secara terus. Jarang perlu. |

## Fokus — minta kraf dalam bahasa manusia

Setiap fokus menarik fail kraf yang berbeza dan menambah berat kepada pakej. Minta hanya
yang adegan ini perlukan; pakej ada siling 120,000 aksara, dan meminta semuanya menyebabkan
fail TERAS digugurkan.

`pakaian` · `fisiologi` · `posisi` · `suara` · `persetujuan` · `privasi` · `kesan` · `ruang` ·
`struktur` · `dialog-intim` · `eksplisit` · `ilmu` · `harem` · `fasa-uk` · `fasa-pulang` ·
`prosa` · `plot` · `klasik` · `momen-rapuh` · `akibat` · `adegan-pertama` · `ironi` · `kiasan` ·
`leksikal` · `pengolahan` · `kesihatan` · `penyesuaian`

## Jalankan

```bash
python3 sistem_pengarang.py rangka <rangka.yaml> --keluaran <permintaan.yaml>
python3 sistem_pengarang.py konteks <permintaan.yaml> --keluaran <pakej.yaml>
```

Perintah pertama mencetak setiap keputusan yang dibuatnya: nama yang diselesaikan kepada fail
mana, umur setiap watak, laluan yang dipilih, dan bendera yang dibuka. Semak cetakan itu
sebelum membina pakej.

## Apa yang diterbitkan sendiri

- `watak` → fail kanun watak, dengan medan yang benar-benar wujud dalam fail itu.
- `lokasi` → fail kanun lokasi.
- Umur setiap watak pada 28 Feb 1996 → bendera jalur umur (`kraf_umur_18_30_diperlukan` dll).
- `skop` → laluan dan pencetus.
- `dialog` → bendera dialog.
- `skop: intim` → bendera kelayakan keintiman.

Watak bawah 18 tahun dilaporkan sebagai AMARAN; adegan intim tidak dibenarkan.

## Had yang diketahui

Penterjemah tidak memilih seksyen kraf halus — ia bergantung pada `pemilih_lalai` laluan.
Bila adegan perlukan sesuatu yang spesifik, gunakan `rujukan_tambahan` (lihat
`00_KAWALAN/INDEKS_TAJUK_KRAF_INTIM.md`).
