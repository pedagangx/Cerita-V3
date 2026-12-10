---
name: author-os
description: Pintu masuk tunggal — boot, router, lifecycle, override order. Baca dahulu setiap sesi.
---

# AUTHOR-OS — Segitiga Larangan

> **Fail ini ialah satu-satunya pintu masuk.** Setiap tugas bermula di sini, mengikut routing di AGENTS.md, dan kembali ke sini untuk audit. Fail lain ialah rujukan terperinci yang fail ini tunjuk.

---

## 1. BOOT (Baca Dahulu — Setiap Sesi)

```
1. AUTHOR-OS.md (fail ini)
2. STATE.md — status semasa setiap unit
3. UNRESOLVED-THREADS.md — benah gantung
4. 02_dinamik/event-log.md — peristiwa lepas (sepintas)
5. 02_dinamik/fakta-kanon.md — semak nama/umur
6. INDEX.md — peta semua fail (kelas saiz + fungsi); kemas kini bila tambah/buang fail
```

---

## 2. FLOW BERFASA (Pipeline dengan Gate)

```
Fasa A: Jana Plot Ringkas → Pengguna LULUS
    ↓
Fasa B: Jana Plot Terperinci → Pengguna LULUS
    ↓
Fasa C: Kunci Plot (kemas kini semua fail dinamik)
    ↓
Fasa D: Jana Prose (per adegan, had ikut jenis adegan, semak per adegan)
    ↓
Fasa E2: Semakan Akhir → Pengguna LULUS
    ↓
Fasa E: Kunci Prose (pindah ke 00_cerita/, kemas kini sistem)
```

**Setiap fasa bermula dan berakhir di AUTHOR-OS.md.** Checklist setiap fasa ada di PANDUAN-SEMAKAN.md.

### Router On-Demand (Baca fail RELEVAN ikut fasa)

| Fasa | Baca |
|------|------|
| A | arc-spine, seed-tracker, fakta-kanon, creative-bible, kernel (AGENTS.md §2), **garis_masa + unit terkunci sebelum/arkib rujukan unit ni** (pencegah halusinasi — kes IM1 16 Sep: fakta biasiswa P4 hilang sebab tak baca) |
| B | SEMUA panduan 09_rujukan/ + skor-tabu + cheat-sheet + bible relevan |
| C | STATE.md, CHAPTER-MEMORY, seed-tracker, arc-spine, skor-tabu, garis_masa, **+ JANA RINGKASAN UNIT** (lihat bawah) |
| D | **RINGKASAN UNIT** (gantikan 5 bacaan), anchor-style, pov, peralihan, deria-ruang, negative, cheat-sheet, konvensyen (memory), **validator-adegan-intim (jika ada adegan intim)** |
| E2 | negative-examples, fakta-kanon, PANDUAN-SEMAKAN, **SENARAI-KATA (grep)** |
| E | 00_cerita/, STATE.md, CHAPTER-MEMORY, logs-kerja, skor-tabu, seed-tracker, **validator-adegan-intim (append adegan intim diluluskan)** |

### RINGKASAN UNIT (Cadangan 16 — wajib semasa Fasa C)

Bila plot terperinci DILULUSKAN, jana SATU fail kecil `11_Draft/Ringkasan-<Unit>.md` yang menggantikan 5 bacaan semasa Fasa D:

1. **Konteks Unit** (musim/waktu/suasana/tubuh semasa/ekonomi/lokasi — dari templat-konteks-unit)
2. **Fakta kanon kritikal unit ni** — tarikh, umur watak terlibat, fakta dari unit terkunci yang adegan ni berdiri atasnya (cth: biasiswa 6 bulan, elaun penaja, umur, status hubungan)
3. **Skor semasa watak terlibat** (dari skor-tabu) + ayunan dirancang
4. **Benih aktif** — ditanam/dituntun/diakui dalam unit ni (S-XX)
5. **Hujung unit sebelum** — perenggan akhir unit terkunci sebelum ni (untuk kontinuiti + nada)
6. **Contoh emas** — 1-2 perenggan dari unit terkunci terdekat untuk nada (bukan semua — hanya untuk kalibrasi gaya)

**Peraturan**: Fasa D MULA dengan baca Ringkasan Unit — bukan rekonstruksi fakta dari ingatan. Jika Ringkasan tiada, jana dahulu sebelum prose.

### GELUNG KOREKSI (Cadangan 17 — peraturan aliran kerja)

Setiap kali pengguna koreksi/tolak/marah:
1. **BERHENTI kerja janaan** — jangan sambung tulis
2. **Tulis koreksi ke conventions.md / gotchas.md (memory) DAHULU** — satu baris pun cukup; kategorikan (bahasa/format/fakta/gaya)
3. **Baru sambung kerja** dengan koreksi dahah terpakai
4. Jika koreksi = fakta kanon salah → kemas kini fail sumber kebenaran + semua rujukan terbitan (PERATURAN KEMAS KINI)

### SENARAI-KATA (Cadangan 13 — semakan mekanikal)

Selepas setiap adegan/output janaan, jalankan grep dari `09_rujukan/SENARAI-KATA.md`. Hit dalam naratif = betul sebelum sambung. Dialog bebas ikut seksyen E fail tu.

---

## 3. OVERRIDE ORDER (Bila Konflik)

```
1. Arahan pengguna (eksplisit)
2. conventions.md (memory — sentiasa loaded)
3. AUTHOR-OS.md (fail ini)
4. AGENTS.md (peraturan terperinci)
5. PANDUAN-SEMAKAN.md (checklist)
6. rujukan (panduan, bible)
```

---

*Fail ini ialah satu-satunya pintu masuk tunggal.*
