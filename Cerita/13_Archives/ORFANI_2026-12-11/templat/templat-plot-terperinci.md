---
name: templat-plot-terperinci
description: Templat standard untuk plot terperinci (Fasa B) Segitiga Larangan. Adegan dengan PEMICU AUTO + CL[XX].
---

# Templat Plot Terperinci (Fasa B) — Segitiga Larangan

> **Tujuan**: Standardkan output Fasa B. Plot terperinci pecah plot ringkas ke adegan dengan beat sheet.
> **Rujukan**: `AUTHOR-OS.md` §7.2, `09_rujukan/formula-adegan-seks.md`, `09_rujukan/panduan-pov.md`

---

## Borang Plot Terperinci (Salin untuk guna)

```
---
name: plot-terperinci-[unit]
description: Plot terperinci [Unit] — [Tajuk]. Fasa B Co-Author.
---

# [Unit]: [Tajuk Kecil] — Plot Terperinci

## Metadata
- **Unit**: [cth: Prolog I]
- **Tajuk**: [Tajuk kecil]
- **Tarikh cerita**: [Bulan/Tahun]
- **POV utama**: [Nama]
- **Jumlah adegan**: [N]
- **Panjang anggaran**: [patah]

## Konteks Unit
- **Musim/Cuaca**: [...]
- **Waktu utama**: [...]
- **Suasana**: [...]
- **Tubuh watak semasa**: [...]
- **Ekonomi**: [...]
- **Lokasi utama**: [...]
- **Modifier GAS/BREK**: [...]

---

## Adegan A[XX]: [Tajuk Adegan]

PEMICU AUTO: #k, #g, #e, [pemicu kontekstual: #s, #o, #i, #m, #h]

**POV**: [Nama watak]
**Lokasi**: [Lokasi]
**Waktu**: [Malam/subuh/petang/dll]
**Tahap eskalasi**: [1-10]

**Deria:**
- Visual: [apa nampak]
- Auditori: [apa dengar]
- Olfaktori: [apa bau]
- Taktil: [apa rasa sentuh]
- Gustatori: [apa rasa mulut — jika relevan]

**Risiko fizikal**: [≥1 — cth: dinding nipis, jiran dengar, pintu tak berkunci]
**Kesan selepas**: [bukti fizikal — cth: bau di baju, kain kusut]

**Seeds:**
- Ditanam: [SXX — deskripsi]
- Diakui: [SXX]
- Dituntun: [SXX]

**Posisi** (jika intim): [cth: misi, doggy, duduk atas]
**Emosi masuk**: [cth: sedih, rindu, marah, bersalah]

**Beat:**
1. [Beat 1 — apa berlaku]
2. [Beat 2 — eskalasi]
3. [Beat 3 — klimaks/puncak]
4. [Beat 4 — selepas/aftercare]

**Panggilan intim** (jika intim): [panggilan ikut fasa skor]
**Dialog intim** (contoh): ["petikan dialog 1", "petikan dialog 2"]

CL[01] [Cadangan Letta untuk penambaikan adegan ini]

---

## Adegan A[XX]: [Tajuk Adegan]
[ULANG FORMAT DI ATAS]

CL[02] [...]

---

## Ringkasan Benih
| ID | Benih | Status | Ditanam/Diakui/Dituntun di |
|----|-------|--------|---------------------------|

## Unresolved Threads
[Benah gantung yang dibawa ke unit seterusnya]
```

---

## Peraturan

1. **PEMICU AUTO wajib** — setiap adegan mesti ada `PEMICU AUTO:` selepas heading
2. **CL[XX] wajib** — setiap adegan mesti ada cadangan di hujung. CL reset per fail (CL[01] di setiap fail baharu)
3. **CL = cadangan, bukan dokumentasi** — jangan catat "ini ditambah", jadi hujah penambaikan
4. **POV satu per adegan** — jangan tukar POV dalam adegan
5. **Risiko ≥1 per adegan** — bunyi, masuk mengejut, anak terjaga, suami balik
6. **Deria ≥2-3 per titik penting** — jangan senaraikan, jalinkan sebagai prosa
7. **Jana per adegan, ≤500 patah** — jangan jana semua sekali
8. **Emosi masuk wajib** — adegan tidak neutral, masuk dengan emosi sedia ada
9. **Posisi + peta anggota** (jika intim) — siapa di mana, apa capai
10. **Aftercare ditenun** — jangan label "Aftercare:", tenun ke naratif
11. **Konteks Unit wajib** — isi sekali per fail, semua adegan guna
12. **Watak masa depan** — JANGAN sebut dalam naratif/beat. CL boleh rujuk sebagai nota perancangan

---

*Dirujuk oleh: `AUTHOR-OS.md` §7.2*
