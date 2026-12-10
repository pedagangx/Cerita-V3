"""Kunci proses dan jurnal tulis dahulu; pulih sebelum bacaan seterusnya.

Semua akses yang memerlukan gambaran konsisten mesti melalui kunci_projek.
Editor luaran yang mengabaikan kunci bukan peserta transaksi.
"""
from __future__ import annotations
from contextlib import contextmanager
from pathlib import Path
import base64, hashlib, json, os, tempfile, threading, uuid

from asas_pelaksanaan import AKAR, KegagalanPelaksanaan, laluan_selamat

_mutex = threading.RLock()
_local = threading.local()
_dir = AKAR / '09_REKOD/TRANSAKSI_V16'
_journal = _dir / 'aktif.json'

def _sync_dir(path):
    if os.name == 'posix':
        fd = os.open(path, os.O_RDONLY)
        try: os.fsync(fd)
        finally: os.close(fd)

def _raw_write(path: Path, data: bytes | None, *, new=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    if data is None:
        path.unlink(missing_ok=True); _sync_dir(path.parent); return
    fd, tmp = tempfile.mkstemp(prefix='.' + path.name + '-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data); stream.flush(); os.fsync(stream.fileno())
        if new:
            try: os.link(tmp, path)
            except FileExistsError as e:
                raise KegagalanPelaksanaan('TOLAK_TULIS_GANTI', str(path.relative_to(AKAR))) from e
            os.unlink(tmp)
        else: os.replace(tmp, path)
        _sync_dir(path.parent)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def _encode(data): return None if data is None else base64.b64encode(data).decode('ascii')
def _decode(data): return None if data is None else base64.b64decode(data, validate=True)
def _dump(data): return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
def _save(data):
    envelope = {'data': data, 'sha256': hashlib.sha256(_dump(data)).hexdigest()}
    _raw_write(_journal, _dump(envelope))

def _recover():
    if not _journal.exists(): return
    try:
        envelope = json.loads(_journal.read_bytes()); data = envelope['data']
        if hashlib.sha256(_dump(data)).hexdigest() != envelope['sha256']:
            raise ValueError('hash jurnal tidak sepadan')
        if data['status'] not in ('PREPARED', 'COMMITTED'): raise ValueError('status jurnal tidak sah')
        side = 'after' if data['status'] == 'COMMITTED' else 'before'
        resolved = [(laluan_selamat(item['path']), _decode(item[side])) for item in data['files']]
        for p, _ in resolved:
            if p == _dir or _dir in p.parents: raise ValueError('sasaran dalaman jurnal')
        for path, content in resolved: _raw_write(path, content)
        data['recovery'] = 'ROLL_FORWARD' if side == 'after' else 'ROLL_BACK'
        _raw_write(_dir / 'sejarah' / (data['id'] + '.json'), _dump(data))
        _raw_write(_journal, None)
    except (KeyError, ValueError, TypeError, OSError) as e:
        raise KegagalanPelaksanaan('PEMULIHAN_JURNAL_GAGAL', str(e)) from e

@contextmanager
def kunci_projek():
    with _mutex:
        if getattr(_local, 'depth', 0):
            _local.depth += 1
            try: yield
            finally: _local.depth -= 1
            return
        _dir.mkdir(parents=True, exist_ok=True)
        with (_dir / 'projek.lock').open('a+b') as handle:
            if os.name == 'nt':
                import msvcrt
                if handle.seek(0, 2) == 0: handle.write(b'0'); handle.flush()
                handle.seek(0); msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            _local.depth = 1
            try:
                _recover()
                yield
            finally:
                _local.depth = 0
                if os.name == 'nt':
                    handle.seek(0); msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
                else: fcntl.flock(handle.fileno(), fcntl.LOCK_UN)

def atom_teks(path, text, *, refuse_overwrite=False):
    with kunci_projek():
        target = laluan_selamat(path)
        _raw_write(target, text.encode('utf-8'), new=refuse_overwrite)
        return target

def urus_fail(changes: dict[str, str | None], *, baharu=()):
    """Semua perubahan atau tiada selepas pemulihan; pemanggil mengesahkan kuasa."""
    with kunci_projek():
        items = []
        seen = set()
        for raw, content in changes.items():
            path = laluan_selamat(raw)
            rel = path.relative_to(AKAR).as_posix()
            if rel in seen or path == _dir or _dir in path.parents:
                raise KegagalanPelaksanaan('SASARAN_TRANSAKSI_TIDAK_SAH', rel)
            seen.add(rel)
            if raw in baharu and path.exists(): raise KegagalanPelaksanaan('TOLAK_TULIS_GANTI', rel)
            items.append({'path': rel, 'before': _encode(path.read_bytes() if path.exists() else None),
                          'after': _encode(content.encode('utf-8') if content is not None else None)})
        if not items: raise KegagalanPelaksanaan('TRANSAKSI_KOSONG', 'Tiada perubahan')
        data = {'id': uuid.uuid4().hex, 'status': 'PREPARED', 'files': items}
        _save(data)
        try:
            for item in items: _raw_write(laluan_selamat(item['path']), _decode(item['after']))
            data['status'] = 'COMMITTED'; _save(data)
        except Exception:
            _recover(); raise
        _recover()
        return data['id']

def pulihkan():
    with kunci_projek(): return {'status': 'SEDIA', 'jurnal_tertangguh': _journal.exists()}
