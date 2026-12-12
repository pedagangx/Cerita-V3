# LAPORAN-VA002-F — SEMAKAN AUDIT VENICE

**Tarikh:** 12 Dis 2026. **Penerima:** pengarang. **Auditor semula:** Venice.
**Keputusan:** 6 dapatan Venice disemak. **4 betul, 3 salah, 3 sudah selesai sebelum audit.**

---

## A. Dapatan Venice yang SALAH (3)

### A1. T14e — "aritmetik rosak: 520 − 525 = −5, baki ditulis 275"

**Salah pada MASA AUDIT; dibetulkan selepas arahan T14e, bukan sebelum.** Pada 997b2b1 skema memang rosak: hanya elaun_sara 520 dan sewa 525 wujud, jadi 520 - 525 = -5. Pembetulan berlaku dalam komit saya selepas arahan T14e datang. Venice betul tentang cacat itu; yang salah ialah tarikh mutasinya. Selepas pembetulan, dosier mengandungi `elaun_sara_gbp: 520` **dan**
`elaun_penginapan_gbp: 280`, dengan `jumlah_masuk_gbp: 800`, `jumlah_keluar_gbp: 525`,
`baki_gbp: 275` dan medan `bukti_aritmetik`. Pengiraan `(520+280) − (280+170+45+30) = 275`
terbukti.

Venice membaca hanya 520 dan 525, maka menyangka elaun penginapan tiada. `uji_ekonomi_london`
sudah wujud dan memaksa elaun penginapan sama dengan sewa, jumlah masuk tepat, dan jumlah
keluar tepat. Empat pemeriksaan.

**Yang tinggal betul daripada T14e:** lanjutan ujian GBP — sudah ada; tiada kerja baharu.

### A2. T15b — "10 Zulhijjah 1416 = 28 April 1996"

**Salah. Raya Haji ialah 27 April.** Anchor 28 April ialah **11 Zulhijjah**, hari kedua raya.

Kesilapan ini berasal daripada kiraan saya sendiri lebih awal, yang Venice ulang tanpa semak.
Disahkan dua arah pada 12 Dis:

- G→H: 26 Apr = 9 Zulhijjah · **27 Apr = 10 Dzulhijjah** · 28 Apr = 11 Dzulhijjah
- H→G: 9 Dzulhijjah = 26 Apr · **10 Dzulhijjah = 27 Apr** · 11 Dzulhijjah = 28 Apr
- Wikipedia: Hari Raya Aidiladha ialah cuti persekutuan pada 10 Zulhijjah

Implikasi plot kekal sama — Prolog bermula **hari kedua raya** — tetapi tarikh mesti betul
sebelum dimasukkan ke TAKWIM_DUNIA.

## B. Dapatan Venice yang BETUL dan sudah dilaksana

### B1. T14d(1) — bilik Maggie tiada dalam pelan LOK-012
Betul. `jumlah_bilik: 1` sedangkan bilik B1 hanyalah bilik utama. **Dilaksana:** bilik B2 (Maggie),
B3 (studio Sophia), B4 (bilik sewa Nazri); `jumlah_bilik: 4`; `bilik_dan_penghuni` diisi.

### B2. T14d(2) — `fungsi_naratif` bersarang 12 lapis
Betul, dan lebih buruk daripada gambaran Venice: lapisan ke-13 pun masih `jalan_cerita` dengan
`satu rentetan`, bukan medan. **Dilaksana:** satu blok bersih — `jalan_cerita`, `tema`,
`per_watak` — dan `uji_prop_chekhov` kini menggagalkan sebarang penyarangan semula.

### B3. R1 — Hashimah "Belum berkahwin"
Sudah dibetulkan sebelum audit (`977ef72`). `luka_batin` dan `kitar_haid.nota_usia` kini selaras
berkahwin. Venice betul tentang cacatnya, hanya lewat.

### B4. R3 — nota "Ramadan di luar Julai 1996"
Betul. Ramadan 1996 bermula ~19 Januari; Julai 1996 langsung tiada Ramadan. **Dilaksana:** nota
`STATUS_PELAKSANAAN.md` dibetulkan dengan tarikh sebenar dan penunjuk ke TAKWIM_KRONOLOGI.

### B5. T14c — perumahan tiada angka
Separuh betul: blok `perumahan` sudah wujud sejak pindaan saya tetapi **tanpa angka**. **Dilaksana:**
sewa kampung RM50–150, bilik kongsi London £45–75/minggu, flat SE1 £600–900/bulan, semua bertanda
keyakinan rendah, dan harga B3+ ditanda TERTUNGGU.

## C. Dapatan Venice yang BETUL tetapi TIDAK dilaksana — perlu keputusan anda

| # | Dapatan | Sebab tertahan |
|---|---|---|
| C1 | T14f(5): "Hafiz bin Osman" bertembung dengan WATAK-031 Hafiz bin Azman, dan patronimiknya mengulang nama bapa Wahida | Perlu pilih nama; cadangan di bawah |
| C2 | T14f(2): sewa Maggie £700 vs sewa Nazri £280 | Dua angka ini mengukur dua perkara berbeza; belum diputuskan |
| C3 | T14f(3): pecahan bekal RM9,300 lima wanita | Perlu angka anda |
| C4 | T14f(4): bekal London Rohani — Venice menulis RM3,000, padahal dosier mencatat **RM1,500** | Angka Venice salah; tempoh liputan tetap tidak diketahui |

**Cadangan nama suami Roslina** (elak pertembungan Hafiz/Haji Osman):

1. **Taufiq bin Salleh** — lembut, tiada pertembungan
2. **Rahman bin Yusof** — tua dan padat, sesuai jurutera 41
3. **Harun bin Idris** — patronimik sepadan dengan moyang Saodah (Idris), mengikat tanpa mengulang

Cadangan saya: **1 (Taufiq)**. Ia paling neutral dan tidak menyeret mana-mana keluarga lain.

### A3. T14f(4) — "bekal London Rohani RM3,000"

**Salah, dan sumber silapnya diketahui.** Angka RM3,000 datang daripada LAPORAN A6-EKONOMI, bukan dosier. Dosier `WATAK-008` mencatat `bekal_london.sumbangan: RM1,500`. Venice memetik laporan lama dan menokoknya; dosier berkata lain. Daripada lima wanita, jumlah rangkaian ialah RM9,300 dan
setara £2,250 — Rohani menyumbang RM1,500 daripada itu. Yang masih belum diketahui ialah
**tempoh** bekal itu sepatutnya menampung, dan itu soalan sebenar.

## D. Venice betul tentang satu lagi perkara — dan ia lebih penting daripada senarainya

Audit Venice menyebut "jadual takwim & berita" tetapi **tidak menyemak** sama ada TAKWIM_DUNIA
sepatutnya wujud dua lapis. Saya sokong dua lapis: TAKWIM_KRONOLOGI kekal cerita terkunci,
TAKWIM_DUNIA lapisan peristiwa awam. Kekuatan cadangan itu ialah ia **tidak menyentuh** fail dikunci.

Kelemahan Venice di sini: ia mengandaikan "takwim tidak memaksa, ia menawar" (T16) tanpa
menyatakan **apa yang berlaku apabila pilihan itu bercanggah dengan adegan yang sudah ditulis**.
Cadangan saya: pilihan takwim yang bercanggah dengan adegan sedia ada mesti kalah, dan
percanggahan direkod, bukan adegan ditulis semula.

## E. Ujian baharu — jurang yang anda minta ditutup

`10_UJIAN/uji_prop_chekhov.py` menguji **janji**, bukan sekadar kehadiran medan:

1. prop bertanda chekhov mesti ada fungsi fizikal, tanda hidup dan bayaran;
2. prop mesti berada dalam ruang yang wujud dalam pelan lantai;
3. lokasi mesti ada `chekhov.insiden` jika ada prop;
4. `fungsi_naratif` tidak boleh bersarang semula;
5. prop mesti ada status kelulusan.

23 lokasi tanpa prop menghasilkan **amaran, bukan gagal** — memaksa semua lokasi berjanji akan
menghasilkan prop hiasan, iaitu hutang, bukan janji.

Hasil: 2 prop, 2 lokasi, 0 gagal, 23 amaran.

## F. Keadaan

Pengesah 49/0, invarian 14/14, ekonomi 40/0, prop lulus. Belum komit sehingga laporan ini
disemak.
