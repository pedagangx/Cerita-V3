#!/usr/bin/env python3
"""Jalankan semua guard 10_UJIAN/uji_*.py dan ringkaskan; kod keluar 1 jika ada gagal.

Setiap guard dijalankan sebagai proses berasingan supaya satu ranap tidak menghentikan
yang lain. Guard yang keluar bukan sifar direkod sebagai gagal.
"""
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
UJIAN = ROOT / '10_UJIAN'

# Guard yang memerlukan hujah atau sengaja bukan guard dijolok.
KECUALI = {'uji_regresi_v16.py', 'semak_keluaran_v16.py', 'jalankan_ujian.py',
           'jalankan_guard.py', 'uji_pelaksanaan_v15.py', 'uji_v16_hidup.py'}

hasil = []
for p in sorted(UJIAN.glob('uji_*.py')):
    if p.name in KECUALI:
        continue
    r = subprocess.run([sys.executable, str(p)], cwd=ROOT, capture_output=True, text=True)
    baris = [x for x in (r.stdout or '').strip().splitlines() if x.strip()]
    akhir = baris[-1] if baris else (r.stderr or '').strip().splitlines()[-1:] or ['']
    akhir = akhir[0] if isinstance(akhir, list) else akhir
    hasil.append({'skrip': p.name, 'lulus': r.returncode == 0, 'ringkas': akhir[:300]})

gagal = [h for h in hasil if not h['lulus']]
laporan = {
    'id_laporan': 'UJI-GUARD',
    'status': 'LULUS' if not gagal else 'GAGAL',
    'dijalankan': len(hasil),
    'lulus': len(hasil) - len(gagal),
    'gagal': len(gagal),
    'hasil': hasil,
}
teks = (yaml.safe_dump(laporan, allow_unicode=True, sort_keys=False)
        if yaml else str(laporan))
(Rakt := ROOT / '09_REKOD' / 'LAPORAN_GUARD.yaml').write_text(teks, encoding='utf-8')

for h in gagal:
    print('- GAGAL', h['skrip'], '|', h['ringkas'])
print(f"{len(hasil)} guard dijalankan; {len(gagal)} gagal")
sys.exit(1 if gagal else 0)
