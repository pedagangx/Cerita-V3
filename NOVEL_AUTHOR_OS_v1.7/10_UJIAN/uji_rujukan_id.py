#!/usr/bin/env python3
"""Ujian rujukan ID watak: setiap WATAK-0xx yang dirujuk mesti wujud dan padan nama.

VA003 4.13b. Rujukan ID salah arah (037 untuk Rohani, 035 untuk suami Aminah) hanya
kelihatan jika nama di sebelahnya dibandingkan dengan dosier. Ujian ini melakukannya.

GAGAL jika:
 1. fail aktif merujuk WATAK-0xx yang tiada dosier;
 2. nama watak muncul dalam jarak dekat dengan ID yang bukan miliknya.
"""
import glob
import os
import re
import sys

import yaml

AKAR = r'C:\Users\User\Documents\NovelAuthorOS\projek\NOVEL_AUTHOR_OS_v1.7'
gagal = []
amaran = []
# rujukan sah di mana nama lain memang subjek ayat (ID dipakai untuk watak kedua/ketiga)
SAH_KONTEKS = {
    ('02_KANON/TAKWIM_KRONOLOGI.yaml', 127): 'Amirah disebut di hujung ayat; nama Nazri subjek',
    ('05_KEADAAN/KEADAAN_HUBUNGAN.yaml', 10): 'Faridah dirujuk melalui rumah Taman Bersatu; Megat subjek',
}

# peta id -> nama pertama
milik = {}
for p in glob.glob(AKAR + r'\02_KANON\PANDUAN_WATAK\WATAK-*.yaml'):
    w = (yaml.safe_load(open(p, encoding='utf-8')) or {}).get('watak') or {}
    milik['WATAK-' + os.path.basename(p)[6:9]] = (w.get('nama_penuh') or '').split()[0].lower()

# nama yang mudah dikenali dalam teks
NAMA = {k: v for k, v in milik.items() if len(v) > 3 and v not in ('datuk', "dato'", 'datin', 'haji', 'nek')}
IDP = re.compile(r'WATAK-0?(\d{1,2})\b')

SKIP = ('_ARKIB', 'DAFTAR_FAIL', 'PANDUAN_WATAK', 'ALIAS_WATAK', 'KEADAAN_UMUR',
        'ORFANI', 'SEJARAH', '12_RINTIS')

for p in glob.glob(AKAR + r'\**\*.yaml', recursive=True) + glob.glob(AKAR + r'\**\*.md', recursive=True):
    if any(s in p for s in SKIP):
        continue
    rel = os.path.relpath(p, AKAR)
    for i, b in enumerate(open(p, encoding='utf-8', errors='ignore').read().splitlines(), 1):
        if b.lstrip().startswith('#'):
            continue          # tajuk lazimnya memperkenalkan watak lain
        for m in IDP.finditer(b):
            if m.group(0) in ('WATAK-000', 'WATAK-00'):
                continue
            wid = 'WATAK-' + m.group(1).zfill(3)
            if wid not in milik:
                gagal.append(f'{rel}:{i} rujuk {wid} yang tiada dosier')
                continue
            # cari nama lain dalam baris yang sama
            teks = b.lower()
            benar = milik[wid]
            if benar in teks:
                continue          # nama ID sendiri muncul; baris mungkin menyebut beberapa watak
            lain_ada = [n for l, n in NAMA.items() if l != wid and n in teks]
            # baris lazimnya menyebut beberapa watak; hanya gagal jika SATU nama lain
            # muncul dan nama ID sendiri tidak (corak salah arah klasik)
            if len(lain_ada) == 1:
                # dalam kanun/keadaan: fail; dalam dokumen semakan: amaran sahaja
                if (rel.replace(os.sep, '/'), i) in SAH_KONTEKS:
                    continue
                if rel.startswith(('02_KANON', '05_KEADAAN')):
                    gagal.append(f'{rel}:{i} {wid} (={benar}) tetapi baris menyebut {lain_ada[0]}')
                else:
                    amaran.append(f'{rel}:{i} {wid} ~ {lain_ada[0]}')

for g in gagal[:16]:
    print('- GAGAL', g)
print(f'{len(milik)} ID; {len(gagal)} gagal; {len(amaran)} amaran')
for a in amaran: print('  AMARAN', a)
sys.exit(1 if gagal else 0)
