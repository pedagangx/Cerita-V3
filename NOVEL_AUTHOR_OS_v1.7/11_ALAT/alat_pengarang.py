"""Jalankan dalam akaun pengarang dipercayai, bukan proses ejen AI."""
import argparse, getpass, json, os, uuid
from pathlib import Path
from datetime import datetime, timedelta, timezone
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from asas_pelaksanaan import AKAR, baca_yaml, cincangan_json
from autoriti_kelulusan import bait

def luar_projek(path):
    p=Path(path).expanduser().resolve()
    if p==AKAR or AKAR in p.parents: raise SystemExit('Kunci peribadi mesti disimpan di luar projek, di bawah akaun pengarang.')
    return p

def tulis_baharu(path, data):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='cmd',required=True)
    key=sub.add_parser('cipta-kunci');key.add_argument('--peribadi',required=True);key.add_argument('--awam',required=True);key.add_argument('--penyemak',required=True)
    sign=sub.add_parser('tandatangan');sign.add_argument('--peribadi',required=True);sign.add_argument('--id-kunci',required=True);sign.add_argument('--penyemak',required=True);sign.add_argument('--skop',required=True);sign.add_argument('--keluaran',required=True)
    args=ap.parse_args();private_path=luar_projek(args.peribadi)
    password=getpass.getpass('Frasa laluan kunci pengarang: ').encode()
    if not password:raise SystemExit('Frasa laluan tidak boleh kosong.')
    if args.cmd=='cipta-kunci':
        private=Ed25519PrivateKey.generate();pub=private.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw).hex()
        kid='PENGARANG-'+uuid.uuid4().hex
        pem=private.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.BestAvailableEncryption(password))
        public={'kunci':{kid:{'penyemak':args.penyemak,'aktif':True,'awam_hex':pub}}}
        tulis_baharu(private_path,pem);tulis_baharu(args.awam,json.dumps(public,indent=2).encode())
        print('ID kunci:',kid);print('Daftarkan kunci awam melalui pentadbir; lindungi fail kawalan daripada proses AI.')
        return
    scope=baca_yaml(args.skop)
    if type(scope) is not dict or set(scope)!={'tindakan','skop'}:raise SystemExit('Fail skop mesti mengandungi tindakan dan skop sahaja.')
    print(json.dumps(scope,ensure_ascii=False,indent=2))
    digest=cincangan_json(scope['skop'])
    if input('Taip LULUSKAN '+digest[:12]+' untuk skop yang dipaparkan: ')!='LULUSKAN '+digest[:12]:raise SystemExit('Tiada kelulusan dikeluarkan.')
    private=serialization.load_pem_private_key(private_path.read_bytes(),password=password)
    if not isinstance(private,Ed25519PrivateKey):raise SystemExit('Kunci mestilah Ed25519.')
    now=datetime.now(timezone.utc)
    payload={'versi':1,'id_kelulusan':uuid.uuid4().hex,'id_projek':baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')['id_projek'],
             'tindakan':scope['tindakan'],'skop_sha256':digest,'penyemak':args.penyemak,'dikeluarkan_pada':now.isoformat(),'luput_pada':(now+timedelta(hours=1)).isoformat()}
    envelope={'muatan':payload,'id_kunci':args.id_kunci,'tandatangan':private.sign(bait(payload)).hex()}
    tulis_baharu(args.keluaran,json.dumps(envelope,ensure_ascii=False,indent=2).encode())
    print('Kelulusan dikeluarkan untuk skop tepat; sah satu jam dan sekali guna.')

if __name__=='__main__':main()
