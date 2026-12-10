#!/usr/bin/env python3
"""Pelayan borang kunci pengarang v2 — Author OS v1.6 (Dis 2026).

TUJUAN: cipta kunci Ed25519 dan tandatangan kelulusan pengarang melalui
pelayar, tanpa terminal. Laluan akar '/' sahaja (pemproksi applet Letta tidak
menghantar sublaluan).

JANJI KERAHASIAAN (fail ini committed ke git SEBELUM diguna — boleh diaudit):
  - Frasa laluan hanya dalam memori proses ini, dihantar ke stdin alat pengarang,
    kemudian dipadam. TIDAK ditulis ke disk. TIDAK dilog.
  - Log pelayan hanya: masa, kaedah, laluan. Tiada frasa.
  - Kunci peribadi disulitkan dengan frasa pengarang; proses ini tidak boleh
    membukanya.
  - Token (medan tersembunyi) ialah pintu masuk sahaja.

Aliran: borang akar menunjukkan TANDATANGAN skop asas bila fail skop wujud;
jika tiada, borang cipta kunci dipaparkan.
"""
import argparse, json, os, secrets, subprocess, sys, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

AKAR_ENJIN = Path('/root/workspace/Letta15/NOVEL_AUTHOR_OS_v1.6')
ALAT = AKAR_ENJIN / '11_ALAT' / 'alat_pengarang.py'
KUNCI_YAML = AKAR_ENJIN / '00_KAWALAN' / 'KUNCI_KELULUSAN.yaml'
PERIBADI = '/root/kunci_pengarang.bin'
SKOP_SEMASA = AKAR_ENJIN / '09_REKOD' / 'LAPORAN_PELAKSANAAN' / 'skop_kunci_kontrak_subuh_v2.yaml'
KEPUTUSAN = '/tmp/kelulusan_baru.json'
sys.path.insert(0, str(AKAR_ENJIN / '11_ALAT'))
from asas_pelaksanaan import baca_yaml, cincangan_json

HALAMAN = """<!doctype html><html lang="ms"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kunci Pengarang — Author OS v1.6</title>
<style>
body{{font-family:system-ui,sans-serif;background:#0f1115;color:#e8e6e3;margin:0;padding:1rem}}
.kad{{background:#171a21;border:1px solid #2a2f3a;border-radius:14px;padding:2rem;max-width:640px;margin:1rem auto}}
h1{{font-size:1.1rem;margin:0 0 .4rem}}
p{{color:#9aa3b2;font-size:.88rem;line-height:1.5}}
input{{width:100%;box-sizing:border-box;padding:.7rem;margin:.35rem 0 .9rem;border-radius:8px;border:1px solid #2a2f3a;background:#0f1115;color:#e8e6e3;font-size:1rem}}
button{{width:100%;padding:.75rem;border:0;border-radius:8px;background:#c8a24a;color:#171a21;font-weight:600;font-size:1rem;cursor:pointer}}
.ok{{color:#7ec98f}}.rosak{{color:#e07a6a}}pre{{background:#0f1115;border:1px solid #2a2f3a;padding:.8rem;border-radius:8px;overflow:auto;font-size:.72rem;max-height:340px}}
.kecil{{font-size:.76rem;color:#6b7280}}b{{color:#e8e6e3}}
</style></head><body><div class="kad">{isi}</div></body></html>"""

def borang_cipta(token, msg='', kelas=''):
    return HALAMAN.format(isi=f"""<h1>Cipta Kunci Pengarang</h1>
<p>Enjin v1.6 perlukan kunci Ed25519 milik pengarang sebelum boleh jana prosa.</p>
{f'<p class="{kelas}">{msg}</p>' if msg else ''}
<form method="post" action="/" autocomplete="off">
<input type="hidden" name="token" value='{token}'>
<input type="password" name="frasa" placeholder="Frasa laluan pengarang" required minlength="6">
<button type="submit">Cipta Kunci</button></form>""")

def borang_tanda(token, skop_teks, digest12, laluan, tindakan, msg='', kelas=''):
    import html as H
    return HALAMAN.format(isi=f"""<h1>Tandatangan Kelulusan — {tindakan}</h1>
<p>Skop di bawah ialah <b>yang akan diluluskan dan dikunci</b>.
Semak, kemudian taip pengesahan untuk meluluskan.</p>
<pre>{H.escape(skop_teks)}</pre>
<p>Untuk meluluskan, taip: <b>LULUSKAN {digest12}</b></p>
{f'<p class="{kelas}">{msg}</p>' if msg else ''}
<form method="post" action="/" autocomplete="off">
<input type="hidden" name="token" value='{token}'>
<input type="hidden" name="skop" value='{H.escape(laluan)}'>
<input type="text" name="sah" placeholder="LULUSKAN {digest12}" required>
<input type="password" name="frasa" placeholder="Frasa laluan pengarang" required>
<button type="submit">Tandatangan Kelulusan</button></form>
<p class="kecil">Kelulusan sah 1 jam, sekali guna, untuk skop tepat ini sahaja.
Frasa tidak dicetak, tidak ditulis ke disk, tidak dilog.</p>""")

def muat_skop(laluan):
    skop = baca_yaml(laluan)
    return skop, cincangan_json(skop['skop'])[:12]

def daftar_kunci_awam(laluan_json):
    data = json.loads(Path(laluan_json).read_text())
    entri = data['kunci']
    s = KUNCI_YAML.read_text(encoding='utf-8')
    if 'kunci: {}' not in s:
        raise SystemExit('KUNCI_KELULUSAN.yaml sudah mempunyai kunci.')
    baris = 'kunci:\n' + ''.join(
        f"  {kid}:\n    penyemak: '{v['penyemak']}'\n    aktif: true\n    awam_hex: {v['awam_hex']}\n"
        for kid, v in entri.items())
    KUNCI_YAML.write_text(s.replace('kunci: {}', baris, 1), encoding='utf-8')
    return list(entri)[0]

def jalankan_alat(hujah, stdin_teks):
    r = subprocess.run([sys.executable, str(ALAT)] + hujah, input=stdin_teks.encode(),
                       capture_output=True, cwd=str(AKAR_ENJIN), timeout=60)
    return r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')

def id_kunci_daftar():
    import yaml
    ky = yaml.safe_load(KUNCI_YAML.read_text(encoding='utf-8'))
    return next(iter(ky.get('kunci') or {}), '')

class Pelayan(BaseHTTPRequestHandler):
    TOKEN = None
    def log_message(self, fmt, *a):
        sys.stderr.write('[kunci] %s %s\n' % (self.command, self.path.split('?')[0][:60]))
    def _tolak(self):
        self.send_response(404); self.end_headers(); self.wfile.write(b'Tidak ditemui')
    def _hantar(self, html, kod=200):
        b = html.encode('utf-8')
        self.send_response(kod); self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == '/' and SKOP_SEMASA.is_file():
            skop, d = muat_skop(str(SKOP_SEMASA))
            return self._hantar(borang_tanda(self.TOKEN, json.dumps(skop, ensure_ascii=False, indent=1), d, str(SKOP_SEMASA), skop.get('tindakan','')))
        if u.path == '/' or u.path == f'/k/{self.TOKEN}':
            return self._hantar(borang_cipta(self.TOKEN))
        self._tolak()
    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        n = int(self.headers.get('Content-Length', 0))
        f = urllib.parse.parse_qs(self.rfile.read(n).decode('utf-8'))
        token = f.get('token', [''])[0]
        frasa = f.get('frasa', [''])[0]
        if u.path == '/' and 'sah' in f and token == self.TOKEN:
            sah = f.get('sah', [''])[0].strip()
            laluan = f.get('skop', [''])[0]
            if not Path(laluan).is_file():
                return self._hantar(HALAMAN.format(isi='<h1>Skop tiada</h1><p>Fail skop tidak ditemui.</p>'), 400)
            skop, d = muat_skop(laluan)
            if sah != f'LULUSKAN {d}':
                return self._hantar(borang_tanda(self.TOKEN, json.dumps(skop, ensure_ascii=False, indent=1), d, laluan, skop.get('tindakan',''),
                                                 'Pengesahan tidak sepadan. Taip semula: LULUSKAN ' + d, 'rosak'))
            try: os.unlink(KEPUTUSAN)
            except FileNotFoundError: pass
            kod, keluar = jalankan_alat(['tandatangan', '--peribadi', PERIBADI, '--id-kunci', id_kunci_daftar(),
                                         '--penyemak', 'N N', '--skop', laluan, '--keluaran', KEPUTUSAN],
                                        frasa + '\n' + sah + '\n')
            if kod != 0:
                return self._hantar(borang_tanda(self.TOKEN, json.dumps(skop, ensure_ascii=False, indent=1), d, laluan, skop.get('tindakan',''),
                                                 'Tandatangan gagal — frasa salah? ' + keluar.strip()[-200:], 'rosak'))
            return self._hantar(HALAMAN.format(isi="""<h1 class="ok">Kelulusan diterbitkan ✓</h1>
<p>Kelulusan asas keadaan telah ditandatangan — sah 1 jam, sekali guna.</p>
<p class="kecil">Balik ke sembang dan beritahu ejen: <b>kelulusan siap</b>.</p>"""))
        if (u.path == '/' or u.path == f'/k/{self.TOKEN}') and 'frasa' in f and token == self.TOKEN:
            if len(frasa) < 6:
                return self._hantar(borang_cipta(self.TOKEN, 'Frasa terlalu pendek (minimum 6 aksara).', 'rosak'))
            kod, keluar = jalankan_alat(['cipta-kunci', '--peribadi', PERIBADI,
                                         '--awam', '/tmp/kunci_awam_baru.json', '--penyemak', 'N N'], frasa + '\n')
            if kod != 0:
                if 'File exists' in keluar:
                    return self._hantar(borang_cipta(self.TOKEN, 'Kunci peribadi sudah wujud — tidak perlu cipta lagi.', 'ok'))
                return self._hantar(borang_cipta(self.TOKEN, 'Alat pengarang gagal: ' + keluar.strip()[-300:], 'rosak'))
            kid = daftar_kunci_awam('/tmp/kunci_awam_baru.json')
            os.unlink('/tmp/kunci_awam_baru.json')
            return self._hantar(HALAMAN.format(isi=f'<h1 class="ok">Kunci dicipta ✓</h1><p>ID: {kid}</p>'))
        self._tolak()

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=8791)
    ap.add_argument('--token', default=secrets.token_urlsafe(18))
    a = ap.parse_args()
    Pelayan.TOKEN = a.token
    print('TOKEN:', a.token)
    ThreadingHTTPServer(('0.0.0.0', a.port), Pelayan).serve_forever()
