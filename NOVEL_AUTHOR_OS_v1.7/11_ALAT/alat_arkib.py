"""Arkib fail beserta SEBAB.md, dan kemas kini DAFTAR_FAIL.

Kegunaan: python 11_ALAT_ARKIB.py <tujuan> <sebab> <laluan...>
"""
import datetime as dt
import sys
from pathlib import Path

E = Path(r'C:\Users\User\Documents\NovelAuthorOS\projek\NOVEL_AUTHOR_OS_v1.7')


def utama():
    if len(sys.argv) < 4:
        print('guna: alat_arkib.py <tujuan> <sebab> <laluan...>')
        return 2
    tujuan, sebab, laluan = sys.argv[1], sys.argv[2], sys.argv[3:]
    hari = dt.date.today().isoformat()
    kotak = E / tujuan / '_ARKIB' / hari
    kotak.mkdir(parents=True, exist_ok=True)
    dipindah = []
    for rel in laluan:
        s = E / rel
        if not s.exists():
            print('TIADA', rel)
            continue
        t = kotak / s.name
        s.rename(t)
        dipindah.append(f'- `{rel}` -> `{t.relative_to(E)}`')
        print('dipindah', rel)
    (kotak / 'SEBAB.md').write_text(
        f'# SEBAB — arkib {hari}\n\nTujuan: `{tujuan}/_ARKIB/{hari}`\n\n'
        f'## Apa berubah\n{sebab}\n\n## Fail\n' + '\n'.join(dipindah) +
        '\n\n## Rujukan\nFail dalam arkib tidak dirujuk oleh enjin. Buka hanya jika '
        'membanding sejarah atau menerima arahan pengarang secara jelas.\n',
        encoding='utf-8', newline='')
    return 0


if __name__ == '__main__':
    raise SystemExit(utama())
