"""Kelulusan Ed25519. Kunci peribadi hanya berada dalam alat pengarang berasingan.

Proses AI tidak patut mempunyai akses kepada kunci peribadi atau hak mengubah
kod, kunci awam dipercayai dan lejar penggunaan. Pengasingan akaun OS diperlukan
jika AI mempunyai akses sistem fail; tandatangan tidak menggantikan pengasingan itu.
"""
from datetime import datetime, timezone
import json, re
from asas_pelaksanaan import (KegagalanPelaksanaan, baca_yaml, cincangan_json,
    waktu_utc_semasa, laluan_selamat)
from kontrak_v16 import wajib

LEJAR = '09_REKOD/LEJAR_KELULUSAN_DIGUNAKAN.yaml'
KUNCI = '00_KAWALAN/KUNCI_KELULUSAN.yaml'

def bait(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')

def sahkan_kelulusan(path, tindakan, skop, *, penyemak=None, semak_guna=True, sah_pada=None):
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    from cryptography.exceptions import InvalidSignature
    envelope = path if isinstance(path,dict) else baca_yaml(path)
    wajib(type(envelope) is dict and set(envelope)=={'muatan','id_kunci','tandatangan'}, 'KELULUSAN_FORMAT_TIDAK_SAH', path)
    p = envelope['muatan']
    fields = {'versi','id_kelulusan','id_projek','tindakan','skop_sha256','penyemak','dikeluarkan_pada','luput_pada'}
    wajib(type(p) is dict and set(p)==fields and type(p['versi']) is int and p['versi']==1, 'KELULUSAN_FORMAT_TIDAK_SAH', path)
    wajib(type(envelope['id_kunci']) is str and type(envelope['tandatangan']) is str,'KELULUSAN_FORMAT_TIDAK_SAH','ID kunci dan tandatangan mesti teks')
    keys = baca_yaml(KUNCI).get('kunci', {})
    key = keys.get(envelope['id_kunci'])
    wajib(type(key) is dict and key.get('aktif') is True, 'KUNCI_KELULUSAN_TIDAK_DIPERCAYAI', envelope['id_kunci'])
    try:
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(key['awam_hex'])).verify(bytes.fromhex(envelope['tandatangan']), bait(p))
    except (ValueError, TypeError, KeyError, InvalidSignature) as e:
        raise KegagalanPelaksanaan('TANDATANGAN_KELULUSAN_TIDAK_SAH', str(path)) from e
    wajib(p['penyemak']==key['penyemak'] and (penyemak is None or penyemak==p['penyemak']), 'IDENTITI_KELULUSAN_TIDAK_SEPADAN', p['penyemak'])
    wajib(p['id_projek']==baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')['id_projek'], 'PROJEK_KELULUSAN_TIDAK_SEPADAN', p['id_projek'])
    wajib(p['tindakan']==tindakan and p['skop_sha256']==cincangan_json(skop), 'SKOP_KELULUSAN_TIDAK_SEPADAN', tindakan)
    wajib(type(p['id_kelulusan']) is str and re.fullmatch(r'[A-Za-z0-9_-]{16,100}',p['id_kelulusan']), 'ID_KELULUSAN_TIDAK_SAH', '')
    try:
        issued=datetime.fromisoformat(p['dikeluarkan_pada']); expiry=datetime.fromisoformat(p['luput_pada'])
        wajib(issued.tzinfo is not None and expiry.tzinfo is not None, 'MASA_KELULUSAN_TIDAK_SAH', '')
        now=datetime.fromisoformat(sah_pada) if sah_pada else datetime.now(timezone.utc)
        wajib(issued <= now < expiry and 0 < (expiry-issued).total_seconds() <= 86400, 'KELULUSAN_LUPUT_ATAU_BELUM_SAH', '')
    except (ValueError,TypeError) as e:
        raise KegagalanPelaksanaan('MASA_KELULUSAN_TIDAK_SAH', '') from e
    ledger=baca_yaml(LEJAR)
    if semak_guna:
        wajib(p['id_kelulusan'] not in ledger['digunakan'], 'KELULUSAN_TELAH_DIGUNAKAN', p['id_kelulusan'])
    return p

def lejar_selepas(kelulusan, rekod):
    ledger=baca_yaml(LEJAR)
    wajib(kelulusan['id_kelulusan'] not in ledger['digunakan'], 'KELULUSAN_TELAH_DIGUNAKAN', kelulusan['id_kelulusan'])
    ledger['digunakan'][kelulusan['id_kelulusan']] = {'pada':waktu_utc_semasa(), 'skop_sha256':kelulusan['skop_sha256'], **rekod}
    return ledger
