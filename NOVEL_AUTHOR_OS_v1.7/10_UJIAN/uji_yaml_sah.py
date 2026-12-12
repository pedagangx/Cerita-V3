#!/usr/bin/env python3
"""Penjaga: setiap fail YAML dalam repo mesti boleh dihurai.

G9/G10 menambah dua fail baharu; satu daripadanya memuatkan backtick yang mematikan YAML dan
hanya dikesan apabila pengesah ranap. Ujian ini menangkapnya terus.
"""
import glob
import os
import sys

import yaml

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rosak = []
for p in glob.glob(os.path.join(AKAR, '**', '*.yaml'), recursive=True):
    if '_ARKIB' in p or '30_DIGANTI' in p:
        continue
    try:
        yaml.safe_load(open(p, encoding='utf-8'))
    except Exception as e:
        rosak.append((os.path.relpath(p, AKAR), str(e)[:90].replace('\n', ' ')))

for r, e in rosak:
    print('- GAGAL', r, '|', e)
print(f'{len(rosak)} gagal')
sys.exit(1 if rosak else 0)
