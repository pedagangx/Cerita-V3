#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path
import sys
import yaml

AKAR = Path(__file__).resolve().parent

VERSI_SISTEM = (AKAR/'VERSI').read_text(encoding='utf-8').strip()

sys.path.insert(0, str(AKAR / "11_ALAT"))
from asas_pelaksanaan import PenghuraiArahan
from asas_pelaksanaan import baca_yaml as baca_yaml_selamat


def baca_yaml(relatif):
    return baca_yaml_selamat(relatif)


def arahan_status(_args):
    projek = baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')
    laluan_3 = baca_yaml('00_KAWALAN/DAFTAR_LALUAN.yaml')['laluan']
    pencetus_2 = baca_yaml('00_KAWALAN/INDEKS_PENCETUS.yaml')['pencetus']
    laporan = baca_yaml('09_REKOD/LAPORAN_UJIAN.yaml')
    print(f"Sistem Pengarang Novel {VERSI_SISTEM}")
    print(f"Fasa projek: {projek['fasa_projek']}")
    pilihan = {True: "dibenarkan", False: "disekat"}
    print(f"Penjanaan prosa: {pilihan[projek['benarkan_penjanaan_prosa']]}")
    print(f"Pemuktamadan kanon: {pilihan[projek['benarkan_pemuktamadan_kanon']]}")
    print(f"Laluan: {len(laluan_3)}. Pencetus: {len(pencetus_2)}.")
    print(f"Ujian terkini: {laporan.get('status')} ({laporan.get('lulus', 0)} lulus, {laporan.get('gagal', 0)} gagal).")
    senarai = projek.get('keputusan_yang_menghalang', [])
    print("Keputusan yang menghalang kemajuan:" if senarai else "Keputusan yang menghalang kemajuan: tiada.")
    for keputusan in senarai:
        print(f"- {keputusan}")


def arahan_laluan(args):
    indeks = baca_yaml('00_KAWALAN/INDEKS_PENCETUS.yaml')['pencetus']
    senarai_2 = baca_yaml('00_KAWALAN/DAFTAR_LALUAN.yaml')['laluan']
    if args.pencetus not in indeks:
        dekat = [t for t in indeks if args.pencetus.strip("/").split(".")[0] in t]
        print(f"Pencetus tidak dikenali: {args.pencetus}")
        if dekat: print('Pencetus yang hampir sepadan: ' + ", ".join(dekat[:8]))
        return 2
    id_laluan = indeks[args.pencetus]['id_laluan']
    laluan_2 = senarai_2[id_laluan]
    from copy import deepcopy
    laluan_2=deepcopy(laluan_2)
    profile=baca_yaml('00_KAWALAN/PROFIL_BACAAN_TUGAS_V16.yaml')['profil'].get(id_laluan)
    if profile:
        laluan_2.update(urutan_bacaan_wajib=profile['wajib'],masukan_bersyarat=profile['bersyarat'],enjin=profile['enjin'])
    print(f"{id_laluan}: {laluan_2['keterangan']}")
    print(f"Enjin: {laluan_2['enjin']}")
    if laluan_2.get('syarat_wajib'):
        print('Syarat wajib:')
        for syarat in laluan_2['syarat_wajib']: print(f"- {syarat}")
    print('Turutan bacaan:')
    for laluan_fail in laluan_2.get('urutan_bacaan_wajib', []): print(f"- {laluan_fail}")
    if laluan_2.get('masukan_bersyarat'):
        print('Rujukan bersyarat:')
        for butiran_2 in laluan_2['masukan_bersyarat']: print(f"- apabila {butiran_2['apabila']}: {butiran_2['laluan_fail']}")
    print(f"Keluaran: {laluan_2['zon_keluaran']}")
    print(f"Perubahan data / pengesahan pengguna: {'ya' if laluan_2['mutasi'] else 'tidak'}/{'ya' if laluan_2['memerlukan_pengesahan_pengguna'] else 'tidak'}")
    projek = baca_yaml('05_KEADAAN/KEADAAN_PROJEK.yaml')
    if id_laluan == 'LALUAN-ADEGAN-PROSA' and not projek['benarkan_penjanaan_prosa']:
        print('DISEKAT: penjanaan prosa disekat semasa penyediaan awal.')
        return 3
    if id_laluan == 'LALUAN-ARKIB-BUKA' and not args.id_dokumen:
        print('DISEKAT: /arkib.buka memerlukan ID dokumen yang tepat.')
        return 3
    return 0


def arahan_cari(args):
    taksonomi = baca_yaml('00_KAWALAN/TAKSONOMI_LABEL_RUJUKAN.yaml')['label']
    if args.label in taksonomi:
        for laluan_fail in taksonomi[args.label]: print(laluan_fail)
        return 0
    padanan_4 = {label: laluan for label, laluan in taksonomi.items() if args.label.lower() in label.lower()}
    if not padanan_4:
        print(f"Tiada padanan label rujukan: {args.label}")
        return 2
    for label, laluan in padanan_4.items():
        print(label)
        for laluan_fail in laluan: print(f"- {laluan_fail}")
    return 0



def arahan_profil(args):
    indeks = baca_yaml('06_BAHAN_RUJUKAN/BAHASA/INDEKS_PROFIL_DIALEK.yaml')
    key = args.nama.strip().lower()
    id_profil = indeks.get('profil_nama_lain_ke', {}).get(key)
    if not id_profil:
        normalisasi = key.upper().replace(" ", "_").replace("-", "_")
        id_profil = normalisasi if normalisasi in indeks.get('profil', {}) else None
    if not id_profil:
        print(f"Nama negeri atau wilayah tidak dikenali: {args.nama}")
        print('Tersedia: ' + ", ".join(sorted(indeks.get('profil_nama_lain_ke', {}))))
        return 2
    rekod = indeks['profil'][id_profil]
    profil = baca_yaml(rekod['laluan_fail'])
    print(f"{id_profil}: {profil['bidang_kuasa']}")
    print(rekod['laluan_fail'])
    print('Keluarga: ' + ", ".join(profil['keluarga_dialek']))
    print('Kelompok daerah: ' + "; ".join(profil['kelompok_daerah']))
    print(f"Kepekatan lalai: {profil['kepekatan_lalai']}; semakan penutur jati pada kepekatan  {profil['kepekatan_yang_memerlukan_semakan_penutur_jati']}+")
    print("Baku: " + profil['contoh_penggunaan']['baku'])
    print('Ringan: ' + profil['contoh_penggunaan']['ringan'])
    print('Amaran:')
    for amaran_2 in profil['amaran_tentang_stereotaip']: print(f"- {amaran_2}")
    return 0


def arahan_skema(args):
    daftar = baca_yaml('00_KAWALAN/DAFTAR_JENIS_ARTIFAK.yaml')
    key = args.jenis_artifak.strip().upper().replace("-", "_")
    rekod = daftar.get('senarai_jenis', {}).get(key)
    if not rekod:
        print(f"Jenis artifak yang tidak diketahui: {args.jenis_artifak}")
        print('Tersedia: ' + ", ".join(sorted(daftar.get('senarai_jenis', {}))))
        return 2
    skema = baca_yaml(rekod['skema'])
    print(f"{key}: {rekod['skema']}")
    print('Laluan penghasilan: ' + ", ".join(rekod['penerbit_laluan']))
    print('Medan kandungan wajib:')
    for medan in skema['medan_kandungan_wajib']: print(f"- {medan}")
    return 0


def arahan_kekurangan(_args):
    laras = baca_yaml('00_KAWALAN/DAFTAR_KEKURANGAN.yaml')
    for kekurangan in laras.get('kekurangan', []):
        print(f"{kekurangan['id_kekurangan']} [{kekurangan['keadaan']}]")
        print(f"  apabila: {kekurangan['keadaan_semasa']}")
        print(f"  tindakan: {kekurangan['tindakan']}")
    return 0


def arahan_susun(_args):
    return subprocess.call([sys.executable, str(AKAR / '11_ALAT/susun_manuskrip.py')], cwd=AKAR)


def arahan_kesan(args):
    sasaran = args.laluan_fail.replace("\\", "/")
    padanan_2 = []
    for folder in ['00_KAWALAN', '04_ENJIN', '08_PENGESAH', '10_UJIAN']:
        for laluan_fail in (AKAR / folder).rglob("*.yaml"):
            if laluan_fail.relative_to(AKAR).as_posix() == sasaran: continue
            if sasaran in laluan_fail.read_text(encoding="utf-8"):
                padanan_2.append(laluan_fail.relative_to(AKAR).as_posix())
    print(f"Bilangan fail yang merujuk kepada {sasaran}: {len(padanan_2)}")
    for pukul in sorted(padanan_2): print(f"- {pukul}")
    return 0


def jalankan_skrip(relatif):
    return subprocess.call([sys.executable, str(AKAR / relatif)], cwd=AKAR)


def jalankan_alat(relatif, hujah):
    return subprocess.call([sys.executable, str(AKAR / relatif), *hujah], cwd=AKAR)


def arahan_konteks(args):
    senarai_nilai = [args.permintaan, '--keluaran', args.keluaran]
    if args.profil: senarai_nilai.extend(['--profil', args.profil])
    return jalankan_alat('11_ALAT/pembina_pakej_konteks.py', senarai_nilai)


def arahan_arahan(args):
    return jalankan_alat('11_ALAT/penyusun_arahan.py', [args.pakej_konteks, '--keluaran', args.keluaran])


def arahan_rangka(args):
    return jalankan_alat('11_ALAT/penterjemah_rangka.py', [args.rangka, '--keluaran', args.keluaran])


def arahan_import_respons(args):
    senarai_nilai = [args.respons, '--konteks', args.konteks]
    if args.keluaran: senarai_nilai.extend(['--keluaran', args.keluaran])
    return jalankan_alat('11_ALAT/penghurai_dan_pembaik_respons.py', senarai_nilai)


def arahan_sediakan_luaran(args):
    senarai_nilai = ['sediakan', args.permintaan, '--direktori-keluaran', args.direktori_keluaran]
    if args.profil: senarai_nilai.extend(['--profil', args.profil])
    return jalankan_alat('11_ALAT/penyesuai_luaran_manual.py', senarai_nilai)


def arahan_import_luaran(args):
    senarai_nilai = ["import", args.respons, '--konteks', args.konteks]
    if args.keluaran: senarai_nilai.extend(['--keluaran', args.keluaran])
    return jalankan_alat('11_ALAT/penyesuai_luaran_manual.py', senarai_nilai)


def arahan_cantum_segmen(args):
    senarai_nilai = [*args.segmen, '--keluaran', args.keluaran, '--id-dokumen', args.id_dokumen, '--tajuk', args.tajuk]
    return jalankan_alat('11_ALAT/penyusun_segmen.py', senarai_nilai)


def arahan_syarat(args):
    senarai_nilai = [args.id_laluan, '--keluaran', args.keluaran]
    if args.permintaan: senarai_nilai.extend(['--permintaan', args.permintaan])
    return jalankan_alat('11_ALAT/penyemak_syarat_pelaksanaan.py', senarai_nilai)


def arahan_semak_bahasa(args):
    senarai_nilai = [args.masukan, '--keluaran', args.keluaran]
    if args.medan: senarai_nilai.extend(['--medan', args.medan])
    return jalankan_alat('11_ALAT/penyemak_bahasa_melayu.py', senarai_nilai)


def arahan_audit_mutu(args):
    senarai_nilai = [args.id_proses, args.subjek, '--keluaran', args.keluaran]
    for bukti in args.bukti: senarai_nilai.extend(['--bukti', bukti])
    if args.perakuan: senarai_nilai.extend(['--perakuan', args.perakuan])
    return jalankan_alat('11_ALAT/pelaksana_audit_mutu.py', senarai_nilai)


def arahan_urus_niaga(args):
    senarai_nilai = [args.spesifikasi, '--keluaran', args.keluaran]
    if args.simulasi: senarai_nilai.append('--simulasi')
    else:
        senarai_nilai.append('--laksanakan')
        senarai_nilai.extend(['--token-kelulusan', args.token_kelulusan or ""])
    return jalankan_alat('11_ALAT/pengurus_urus_niaga_perubahan.py', senarai_nilai)


def arahan_ubah_status_artifak(args):
    senarai_nilai = [args.tindakan, args.sumber_rujukan, '--pelaku', args.pelaku, '--sebab', args.sebab or "", '--resit', args.resit]
    return jalankan_alat('11_ALAT/kitar_hayat_artifak.py', senarai_nilai)


def arahan_luluskan(args):
    senarai_nilai = [
        args.sumber_rujukan,
        '--penyemak', args.penyemak,
        '--sahkan', 'LULUSKAN',
        '--laporan-pengesah', args.laporan_pengesah,
        '--rekod-kelulusan', args.rekod_kelulusan,
    ]
    return jalankan_alat('11_ALAT/luluskan_artifak.py', senarai_nilai)


def arahan_memori(args):
    from memori_adegan import unjur
    from asas_pelaksanaan import baca_yaml
    kad=baca_yaml(args.kad)
    print(yaml.safe_dump(unjur(kad.get('memori_adegan',kad)),allow_unicode=True,sort_keys=False))


def utama():
    if len(sys.argv)>1 and sys.argv[1]=='v16':
        from pelaksanaan_v16 import utama as v16
        return v16(sys.argv[2:])
    penghurai = PenghuraiArahan(description='Sistem Pengarang Novel untuk kegunaan setempat. Pilih perintah bagi tugas yang hendak dijalankan.')
    sub = penghurai.add_subparsers(dest='perintah', required=True)
    p = sub.add_parser("memori"); p.add_argument("kad"); p.set_defaults(func=arahan_memori)
    p = sub.add_parser("status"); p.set_defaults(func=arahan_status)
    p = sub.add_parser('laluan'); p.add_argument('pencetus'); p.add_argument('id_dokumen', nargs="?"); p.set_defaults(func=arahan_laluan)
    p = sub.add_parser('cari'); p.add_argument('label'); p.set_defaults(func=arahan_cari)
    p = sub.add_parser('profil'); p.add_argument('nama'); p.set_defaults(func=arahan_profil)
    p = sub.add_parser('skema'); p.add_argument('jenis_artifak'); p.set_defaults(func=arahan_skema)
    p = sub.add_parser('kekurangan'); p.set_defaults(func=arahan_kekurangan)
    p = sub.add_parser('susun'); p.set_defaults(func=arahan_susun)
    p = sub.add_parser('kesan'); p.add_argument('laluan_fail'); p.set_defaults(func=arahan_kesan)
    p = sub.add_parser("audit"); p.set_defaults(func=lambda _a: jalankan_skrip('08_PENGESAH/sahkan_sistem.py'))
    p = sub.add_parser('uji'); p.set_defaults(func=lambda _a: jalankan_skrip('10_UJIAN/jalankan_ujian.py'))
    p = sub.add_parser('alat-pengarang'); p.set_defaults(func=lambda _a: jalankan_skrip('11_ALAT/alat_pengarang.py'))
    p = sub.add_parser('cipta-artifak'); p.set_defaults(func=lambda _a: jalankan_skrip('11_ALAT/cipta_artifak.py'))
    p = sub.add_parser('semak-rintis'); p.set_defaults(func=lambda _a: jalankan_skrip('11_ALAT/semak_rintis.py'))
    p = sub.add_parser('konteks'); p.add_argument('permintaan'); p.add_argument('--keluaran', required=True); p.add_argument('--profil'); p.set_defaults(func=arahan_konteks)
    p = sub.add_parser('arahan'); p.add_argument('pakej_konteks'); p.add_argument('--keluaran', required=True); p.set_defaults(func=arahan_arahan)
    p = sub.add_parser('rangka'); p.add_argument('rangka'); p.add_argument('--keluaran', required=True); p.set_defaults(func=arahan_rangka)
    p = sub.add_parser('import-respons'); p.add_argument('respons'); p.add_argument('--konteks', required=True); p.add_argument('--keluaran'); p.set_defaults(func=arahan_import_respons)
    p = sub.add_parser('sediakan-luaran'); p.add_argument('permintaan'); p.add_argument('--direktori-keluaran', required=True); p.add_argument('--profil'); p.set_defaults(func=arahan_sediakan_luaran)
    p = sub.add_parser('import-luaran'); p.add_argument('respons'); p.add_argument('--konteks', required=True); p.add_argument('--keluaran'); p.set_defaults(func=arahan_import_luaran)
    p = sub.add_parser('cantum-segmen'); p.add_argument('segmen', nargs="+"); p.add_argument('--keluaran', required=True); p.add_argument('--id-dokumen', required=True); p.add_argument('--tajuk', required=True); p.set_defaults(func=arahan_cantum_segmen)
    p = sub.add_parser('syarat'); p.add_argument('id_laluan'); p.add_argument('--permintaan'); p.add_argument('--keluaran', required=True); p.set_defaults(func=arahan_syarat)
    p = sub.add_parser('semak-bahasa'); p.add_argument('masukan'); p.add_argument('--medan'); p.add_argument('--keluaran', required=True); p.set_defaults(func=arahan_semak_bahasa)
    p = sub.add_parser('audit-mutu'); p.add_argument('id_proses'); p.add_argument('subjek'); p.add_argument('--bukti', action="append", default=[]); p.add_argument('--perakuan'); p.add_argument('--keluaran', required=True); p.set_defaults(func=arahan_audit_mutu)
    p = sub.add_parser('urus_niaga'); p.add_argument('spesifikasi'); tx = p.add_mutually_exclusive_group(required=True); tx.add_argument('--simulasi', action="store_true"); tx.add_argument('--laksanakan', action="store_true"); p.add_argument('--token-kelulusan'); p.add_argument('--keluaran', required=True); p.set_defaults(func=arahan_urus_niaga)
    p = sub.add_parser('ubah-status-artifak'); p.add_argument('tindakan', choices=['serahkan', 'pulangkan', 'tolak', 'buka_semula']); p.add_argument('sumber_rujukan'); p.add_argument('--pelaku', required=True); p.add_argument('--sebab', default=""); p.add_argument('--resit', required=True); p.set_defaults(func=arahan_ubah_status_artifak)
    p = sub.add_parser('luluskan'); p.add_argument('sumber_rujukan'); p.add_argument('--penyemak', required=True); p.add_argument('--laporan-pengesah', required=True); p.add_argument('--rekod-kelulusan', required=True); p.set_defaults(func=arahan_luluskan)
    args = penghurai.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(utama())
