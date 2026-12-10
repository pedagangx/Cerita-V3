# Laporan Ujian S02 — Kuih ke Rumah Naimah

**Tarikh:** 28 Nov 2026 · **Laluan:** LALUAN-RINTIS-PERCUBAAN · **Pakej:** 95,933 aksara / 12,425 perkataan
**Segmen:** 4 · 2,340 patah perkataan · setiap segmen ≤800

| Segmen | Detik | Patah | Median | % pendek | Larian | Bahasa |
|---|---|---|---|---|---|---|
| 1 | KUIH→TUALA→BAU→PELUK-CIUM→TUALA-JATUH | 698 | 18 | 0.0% | 0 | LULUS |
| 2 | DINDING→SEDAR→HISAP→MASUK | 605 | 20 | 0.0% | 0 | LULUS |
| 3 | KLIMAKS-NAIMAH→MEJA→PANCUT | 798 | 14.5 | 9.1% | 1 | LULUS |
| 4 | SALIM-TIBA→SALAM-RAMAS | 408 | 17 | 4.3% | 1 | LULUS |

## Keputusan

| Semakan | Keputusan |
|---|---|
| `audit` sistem | LULUS 49/1/0 |
| `uji` sistem | LULUS 189/189 |
| `konteks` | SEDIA |
| `semak-bahasa` segmen 1 | LULUS |
| `audit-mutu SEGMEN_PROSA` 4 segmen | DISEKAT (perakuan manual belum) |
| `irama_ayat_aliran` (4 segmen) | **LULUS** semua |

## Perbandingan dengan draf AI luar

| Ukuran | Draf AI luar | Segmen 1 S02 |
|---|---|---|
| Median patah perkataan | 3 | 18 |
| Ayat ≤3 patah | 58.5% | 0.0% |
| Larian pendek berturutan | 12 | 0 |
| Ayat terpanjang | 15 | 41 |

## Pembaikan enjin yang diuji di sini

1. `had_irama_ayat` dalam `03_GAYA/CIRI_SUARA_PENCERITA.yaml` — had berangka, kini dimuat.
2. `contoh-kesilapan.md` §8 + `panduan-panjang-irama.md` kini dimuat oleh laluan prosa dan rintis.
3. Jenis semak `IRAMA_AYAT` + `irama_ayat_aliran` (GAGAL) dalam `SEGMEN_PROSA`.

## Percanggahan yang perlu keputusan pengarang

1. **Pancut luar — DISELESAIKAN.** Arahan pengarang 28 Nov 2026: ikut `peraturan_seks` Naimah (`subur → pancut luar`). Segmen 3 ditulis dengan Nazri menarik keluar. Kanun tidak berubah.
2. **Umur bayi — DISELESAIKAN (ujian sahaja).** Arahan pengarang: bayi Naimah **3 bulan**. Dicatat dalam `permintaan.yaml` sahaja (`nota_ujian`); fail kanun tidak disentuh.
3. **Umur Salina.** `LOK-009` menyatakan Salina 14; memori projek menyatakan 9. Tidak menjejaskan adegan ini (Salina tidur), tetapi perlu diselaraskan.
4. **Celah audit.** 35 daripada 40 fail kraf `SENI_PENCERITAAN/` masih tidak dimuat oleh laluan walaupun didakwa dalam `LEJAR_PENGGUNAAN_RUJUKAN.yaml`. Audit kekal 43/43 kerana ia tidak menyemak muatan sebenar.

## Semakan semula segmen 3 — 29 Nov 2026

Segmen 3 ditulis semula dua kali selepas laporan asal. Versi berkuat kuasa kini **798 patah**.

| Versi | Patah | Median | Ciri | Nasib |
|---|---|---|---|---|
| asal | 629 | 20.0 | Naimah penuh dalaman; Nazri hampir tiada rasa | arkib |
| v2 | 757 | 16.0 | + deria & kehendak Nazri (DISEMBER-KAMERA-017) | arkib |
| **v3** | **798** | **14.5** | + ilmu pemanis sebagai daya autonomi (DISEMBER-ILMU-018) | **berkuat kuasa** |

Dua versi lama: `07_ARTIFAK/30_DIGANTI_ATAU_DITAMATKAN/ARKIB_SEGMEN_03_2026-11-29/`.

Sebab: pengarang melaporkan Nazri membaca seperti "zombie atau mesin seks". Punca dikenal pasti —
ilmu pemanis dinamakan dalam premis tetapi **tiada dalam mana-mana mesin adegan** (`04_ENJIN/`
dan `03_GAYA/` sifar sebutan), jadi satu-satunya penjelasan yang tinggal untuk tarikan wanita
ialah teknik Nazri. Ilmu kini dipecah kepada **latar** (+15 permanen) dan **lonjakan** (0–25,
autonomi). Kesan prosa wajib: setiap adegan intim mesti ada sekurang-kurangnya satu detik di mana
tubuh wanita bertindak mendahului keputusannya.

## Fail

- `permintaan.yaml`, `pakej_konteks.yaml`
- `segmen_01.yaml` … `segmen_04.yaml`, `audit_mutu_0N.yaml`, `semak_bahasa_0N.yaml`
