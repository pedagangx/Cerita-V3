# Novel Author OS v1.7 — Baca Dahulu

Ini satu-satunya pintu masuk dokumen. Abaikan `ARAHAN_AI_v1.6.md`, `MULA_DI_SINI_v1.6.md` dan `MULA_RC2.md`; ketiga-tiganya arkib generasi lama.

## Mula

1. `../Cerita/AUTHOR-OS.md` — pintu masuk operasi.
2. `../Cerita/AGENTS.md` — peraturan prosa.
3. `STATUS_PELAKSANAAN.md` — apa yang sudah dan belum siap.

## Kanun

| Bahan | Lokasi |
|---|---|
| Watak | `02_KANON/PANDUAN_WATAK/` |
| Induk watak (cermin) | `02_KANON/PANDUAN_WATAK.yaml` |
| Lokasi | `02_KANON/PANDUAN_LOKASI/` |
| Peta lokasi | `02_KANON/PANDUAN_LOKASI/PEMETAAN_LOKASI.yaml` |
| Kontrak naratif | `01_PROJEK/KONTRAK_NARATIF.yaml` |
| Ilmu warisan | `02_KANON/KANUN_ILMU.yaml` |
| Hubungan (tangga, peringkat, hormat) | `02_KANON/KANUN_HUBUNGAN.yaml` |
| Aturan adegan | `02_KANON/ATURAN_ADEGAN.yaml` |
| Takwim dunia | `02_KANON/TAKWIM_DUNIA.yaml` |
| Gaya dan laras | `03_GAYA/` |
| Keadaan | `05_KEADAAN/` |

## Jalankan

```bash
python -m pip install -r keperluan.txt
python sistem_pengarang.py status
python sistem_pengarang.py laluan /plot.ringkas
python sistem_pengarang.py laluan /adegan.prosa
python sistem_pengarang.py audit
python sistem_pengarang.py uji
```

Sistem menggunakan Python 3 dan PyYAML. Jika perintah `python3` diguna pada sistem anda, gantikan.

`laluan` menunjukkan turutan bacaan bagi tugas. `audit` menyemak struktur dan rujukan. `uji` menjalankan himpunan ujian termasuk ujian penolakan.

## Konsep

| Istilah | Maksud |
|---|---|
| Kanun | Fakta cerita yang diterima — tarikh lahir, pertalian, peristiwa yang ditetapkan |
| Keadaan | Kedudukan pada waktu tertentu — siapa tahu apa, di mana objek disimpan |
| Artifak | Hasil kerja berjenis dan berversi |
| Detik cerita | Perubahan kecil dalam tindakan, emosi atau pengetahuan |
| Pakej konteks | Sumber yang dipilih untuk satu tugas |
| Laluan | Susunan bacaan, syarat dan destinasi bagi satu pencetus |

## Peraturan kanun

Satu fakta, satu rumah. Fakta disimpan dalam satu fail sahaja; fail lain merujuk. Cermin
(mis. induk watak) dijana, bukan disunting tangan. Kanun tidak menyimpan nombor bab atau
kod generasi lama; tarikh penjadualan adegan milik artifak plot.

Fail dalam `_ARKIB` tidak dirujuk enjin. Buka hanya untuk sejarah atau arahan jelas.

## Had

Had keras 800 patah perkataan bagi keseluruhan respons termasuk metadata. Sasaran prosa 680. Pecahkan adegan panjang di sempadan detik dan bawa kapsul sambungan.

Pakej ada siling 120,000 aksara. Jangan minta semua fokus serentak.

## Umur dan garis masa

Had dewasa projek: 18 tahun untuk semua tema. Persetujuan mesti aktif dan boleh ditarik balik.

JAM_INDUK bermula 28 April 1996, subuh. Umur diterbitkan daripada `kelahiran_tarikh` dosier, bukan ditulis manual.

## Rujukan bahasa

Pencerita menggunakan bahasa Melayu baku Malaysia; istilah baku DBP, iaitu *faraj* dan *zakar*. Dialog ikut profil dialek watak. Tiada ejaan fonetik.
