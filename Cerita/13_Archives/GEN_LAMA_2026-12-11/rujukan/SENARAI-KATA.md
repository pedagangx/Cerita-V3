---
name: senarai-kata
description: "SENARAI-KATA — fail semakan mekanikal BM Baku. Satu arahan grep untuk semua kata dilarang, pasangan Indonesia→Baku, dan corak dilarang. Guna selepas setiap janaan prose/plot. Keputusan pengguna 16 Sep 2026 (cadangan 13)."
---

# SENARAI-KATA — Semakan Mekanikal (grep selepas setiap janaan)

> **Cara guna**: selepas setiap adegan/output dijana, jalankan grep di bawah ( seksyen GREP SIAP GUNA). Semua hit dalam NARATIF mesti dibetulkan. Dialog bebas (loghat natural) KECUALI kata bertanda [semua].

## A. Indonesia → BM Baku Malaysia (NARATIF sahaja; dialog loghat bebas)

| Salah | Betul |
|---|---|
| adalah (definisi) | ialah |
| karena | kerana |
| bisa | boleh |
| sekarang | kini |
| selalu | sentiasa |
| saja | sahaja |
| sadar | sedar |
| keinganan | keinginan |
| kekinian | semasa/kekeluargaan |
| template | templat |
| daftar isi | senarai kandungan |
| setelah | selepas |
| tapi (naratif) | tetapi |
| keram | sejuk / dingin |
| cubu | cuba |
| tetelak | tetek |
| saket | sakit |
| admit | mengaku |
| fahal | faham |
| pendah | pendek |
| lapau | nipis |
| sekeling | sekeliling |
| isyhtihar | (letak/menyatakan) |

## B. English dalam NARATIF → BM (istilah teknikal ditetapkan dikekal)

| Salah (naratif) | Betul |
|---|---|
| through | melalui / meresap melalui |
| gym | senaman |
| suit | setelan |
| sweater | sweter |
| shopping | membeli-belah |
| girlfriend | kekasih |
| landladies | tuan rumah |
| gossip | gosip |
| flashback | kilas balik |
| last | terakhir / akhir sekali |
| putting | puting |
| zinc (ejaan) | zink |

**Istilah yang dikekal (ditetapkan pengguna)**: POV, plot, klimaks, TRIGGER, GAS, BREK, Aftercare, narrative, intensity, peak, arousal, blouse→blaus, vibrator, trading, blazer, skirt.

## C. Ejaan BM Baku (semua konteks)

| Salah | Betul |
|---|---|
| putting | puting |
| otim | otot |
| tali leter | tali leher |
| macarapemimpin | (typo — semak) |

## D. Corak dilarang — NARATIF [semua konteks]

- `yang ada 'petikan'` — cth: ~~senyum yang ada "jangan tanya"~~ → senyum nipis / senyum yang tak sampai ke mata
- `yang ada noun` sebagai subteks — cth: ~~mata yang ada cinta~~ → mata yang lembut
- Ukuran berangka — ~~36C~~, ~~34D~~ → tunjuk melalui penerima
- Katalog berangka — ~~Minggu pertama:~~, ~~PUSING 1:~~, ~~Pertama:/Kedua:~~ → naratif mengalir
- Label/heading dalam naratif — ~~Aftercare:~~, ~~Kebalikan.~~ → konsep jadi naratif
- Rujukan struktur dari dalam naratif — ~~Di Intermission II...~~ (dinding keempat)
- Bayangan bernombor — ~~Bayangan pertama:~~ → kenangan mengalir
- Blok psikologi watak (analisis narator) → tindakan/deria/fikiran italik
- Kilas balik blok → konteks lepas tenun satu ayat dalam aliran masa kini
- Ayat pendek 3+ berturutan (corak robot) → maks 3 per adegan untuk penekanan
- Motif sama >3 kali per fail → pengenalan + peneguhan + klimaks sahaja
- Watak masa depan sebelum diperkenalkan (kecuali CL nota perancangan)
- "Nazri tangan naik" (nama+anggota katalog) → "Tangan Nazri naik" (anggota dulu)

## E. Kata yang perlu kekal natural dalam DIALOG (jangan betulkan)

- "tapi" dalam dialog — natural bercakap
- Loghat leksikal: hang, pi, dok, -lah/-loh/-mah
- "bisa/saja/sekarang" dalam dialog loghat Indonesia watak — ikut bible bahasa watak
- English dialog ikut peraturan bahasa: Melayu+Inggeris=English, Melayu+Melayu=Malay, Melayu+Lain=English

## GREP SIAP GUNA (naratif — jalankan selepas setiap adegan)

```bash
grep -nE " adalah | karena | bisa | sekarang | selalu | saja | sadar | tapi | keram | cubu | tetelak | saket | admit | fahal | pendah | lapau | sekeling | through | putting | otim " FAIL.md
grep -nE "36[A-Z]|34[A-Z]|PUSING [0-9]|Minggu (pertama|kedua|ketiga)|Bayangan (pertama|kedua)" FAIL.md
grep -n "yang ada" FAIL.md
```

**Peraturan**: hit dalam naratif = betulkan sebelum sambung. Hit dalam dialog = semak seksyen E dulu. Selepas betul, grep semula sehingga 0 (kecuali dialog sahaja).
