#!/usr/bin/env python3
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from asas_pelaksanaan import PenghuraiArahan, baca_yaml, KegagalanPelaksanaan, laluan_selamat, relatif, yaml_tekal
from storan_berjurnal import kunci_projek, urus_fail
import hashlib
import sys
import yaml

AKAR = Path(__file__).resolve().parents[1]
DILULUSKAN = AKAR / '07_ARTIFAK' / '20_DILULUSKAN_DAN_DIKUNCI'


def sahkan_kunci(laluan_fail, data):
    from pencari_artifak import sahkan_kunci_integriti
    try: sahkan_kunci_integriti(laluan_fail,data)
    except KegagalanPelaksanaan as e: return str(e)
    return None


def baca_senarai_calon():
    rekod_3, ralat_2 = [], []
    for laluan_fail in sorted(DILULUSKAN.rglob("*.yaml")):
        try:
            data = baca_yaml(laluan_fail)
        except Exception as exc:
            ralat_2.append(f"{laluan_fail.relative_to(AKAR)}: {exc}")
            continue
        if data.get('jenis_artifak') != 'DRAF_PROSA':
            continue
        rel = laluan_fail.relative_to(AKAR).as_posix()
        if data.get("status") != 'DILULUSKAN_DAN_DIKUNCI':
            ralat_2.append(f"{rel}: artifak prosa tidak DILULUSKAN_DAN_DIKUNCI")
            continue
        kunci_ralat = sahkan_kunci(laluan_fail, data)
        if kunci_ralat:
            ralat_2.append(f"{rel}: {kunci_ralat}")
            continue
        kandungan = data.get('kandungan') or {}
        required = {'id_bab', 'urutan_bab', 'id_adegan', 'urutan_adegan', 'prosa'}
        tiada = sorted(required - set(kandungan))
        if tiada:
            ralat_2.append(f"{rel}medan kandungan yang hilang {tiada}")
            continue
        if data.get('belum_diputuskan_keputusan'):
            ralat_2.append(f"{rel}Kompilasi blok keputusan yang belum diselesaikan")
            continue
        rekod_3.append((laluan_fail, data))
    return rekod_3, ralat_2


def sahkan_dan_isih(rekod_3):
    ralat_2, dilihat = [], set()
    for laluan_fail, data in rekod_3:
        kandungan = data['kandungan']
        key = (kandungan['id_bab'], kandungan['id_adegan'])
        if key in dilihat:
            ralat_2.append(f"pendua bab/adegan kekunci {key}")
        dilihat.add(key)
        if any(type(kandungan[k]) is not int or kandungan[k]<1 for k in ('urutan_bab','urutan_adegan')):
            ralat_2.append(f"{laluan_fail.relative_to(AKAR)}: medan pesanan mesti integer")
    diperintahkan = sorted(rekod_3, key=lambda butiran_2: (
        butiran_2[1]['kandungan'].get('volum_urutan', 1), butiran_2[1]['kandungan']['urutan_bab'],
        butiran_2[1]['kandungan']['urutan_adegan'], butiran_2[1]['id_dokumen'],
    ))
    return diperintahkan, ralat_2


def olah_markdown(rekod_3, profil, peta_tajuk=None):
    if peta_tajuk is None:
        peta_tajuk, _ralat_tajuk = baca_tajuk_bab()
    baris_2 = [f"# {profil.get('manuskrip_tajuk') or 'TAJUK MANUSKRIP TIDAK DIKENALI'}", ""]
    if profil.get('manuskrip_subtajuk'):
        baris_2.extend([f"*{profil['manuskrip_subtajuk']}*", ""])
    terakhir_bab = None
    sertakan_bab_tajuk = profil.get('sertakan_bab_tajuk', profil.get('bab_pecah', True))
    for _laluan_fail, data in rekod_3:
        kandungan = data['kandungan']
        if kandungan['id_bab'] != terakhir_bab:
            id_bab = kandungan['id_bab']
            butiran_bab = peta_tajuk.get(id_bab) or {}
            tajuk = butiran_bab.get('tajuk_bab') or kandungan.get('bab_arah')
            subtajuk = butiran_bab.get('subtajuk_bab')
            if not sertakan_bab_tajuk:
                pass
            elif tajuk:
                baris_2.extend([f"## {tajuk}", ""])
                if subtajuk:
                    baris_2.extend([f"*{subtajuk}*", ""])
            else:
                baris_2.extend([f"## {id_bab}", ""])
            terakhir_bab = id_bab
        if kandungan.get('adegan_arah') and profil.get('sertakan_adegan_tajuk', False):
            baris_2.extend([f"### {kandungan['adegan_arah']}", ""])
        baris_2.extend([str(kandungan['prosa']).strip(), ""])
        if profil.get('adegan_pemisah') and rekod_3[-1][1]['id_dokumen'] != data['id_dokumen']:
            baris_2.extend([profil['adegan_pemisah'], ""])
    return "\n".join(baris_2).rstrip() + "\n"


def baca_tajuk_bab():
    """Peta id_bab -> {tajuk_bab, subtajuk_bab} daripada artifak KONTRAK_BAB yang diluluskan.

    Tajuk bab ialah satu-satunya sumber kebenaran bagi tajuk yang dilihat pembaca.
    Tajuk adegan tidak pernah masuk ke sini.
    """
    peta, ralat_2 = {}, []
    for laluan_fail in sorted(DILULUSKAN.rglob("*.yaml")):
        try:
            data = baca_yaml(laluan_fail)
        except Exception:
            continue
        if data.get('jenis_artifak') != 'KONTRAK_BAB':
            continue
        if data.get('status') != 'DILULUSKAN_DAN_DIKUNCI':
            continue
        error=sahkan_kunci(laluan_fail,data)
        if error:
            ralat_2.append(error);continue
        kandungan = data.get('kandungan') or {}
        id_bab = kandungan.get('id_bab')
        if not id_bab:
            continue
        tajuk = kandungan.get('tajuk_bab')
        if not tajuk:
            ralat_2.append(f"{laluan_fail.relative_to(AKAR)}: KONTRAK_BAB tanpa tajuk_bab")
            continue
        if id_bab in peta: ralat_2.append('Kontrak bab pendua: '+id_bab)
        peta[id_bab] = {'tajuk_bab': tajuk, 'subtajuk_bab': kandungan.get('subtajuk_bab')}
    return peta, ralat_2


def _utama():
    penghurai = PenghuraiArahan(description='Susun manuskrip daripada prosa yang diluluskan dan mempunyai rekod penguncian sah.')
    penghurai.add_argument('--tulis-keluaran', help='Keluaran letupan.md;fail sedia ada tidak pernah ditulis semula')
    penghurai.add_argument('--profil', default='01_PROJEK/PROFIL_PENYUSUNAN_MANUSKRIP.yaml')
    args = penghurai.parse_args()
    profil_laluan_fail = AKAR / args.profil
    profil = baca_yaml(profil_laluan_fail)
    rekod_3, ralat_2 = baca_senarai_calon()
    rekod_3, urutan_ralat = sahkan_dan_isih(rekod_3)
    ralat_2.extend(urutan_ralat)
    if profil.get('manuskrip_tajuk') in {None, 'WAJIB_BELUM_DIPUTUSKAN'}:
        ralat_2.append('manuskrip_tajuk ialah belum diputuskan')
    if profil.get('pengarang_nama_atau_nama_samaran') in {None, 'WAJIB_BELUM_DIPUTUSKAN'}:
        ralat_2.append('pengarang_nama_atau_nama_samaran ialah belum diputuskan')
    print(f"Artifak prosa yang layak disusun: {len(rekod_3)}")
    if ralat_2:
        print('DISEKAT:')
        for ralat in ralat_2: print(f"- {ralat}")
        return 1
    if not rekod_3:
        print('DISEKAT: tiada yang diluluskan DRAF_PROSA artifak')
        return 1
    titles,errors=baca_tajuk_bab()
    if errors: print(errors);return 1
    teks_yang_diolah = olah_markdown(rekod_3, profil,titles)
    nilai_cincangan = hashlib.sha256(teks_yang_diolah.encode("utf-8")).hexdigest()
    print(f"SHA256: {nilai_cincangan}")
    print('Urutan:')
    for _laluan_fail, data in rekod_3:
        kandungan = data['kandungan']
        print(f"- {kandungan['urutan_bab']:04d}.{kandungan['urutan_adegan']:04d} {data['id_dokumen']}")
    if not args.tulis_keluaran:
        print('Larian kering sahaja. Lulus --tulis-keluaran untuk membuat pembinaan Markdown baharu.')
        return 0
    keluaran = laluan_selamat(args.tulis_keluaran)
    if keluaran.parent != AKAR/'07_ARTIFAK/30_TERBITAN' or keluaran.suffix!='.md':
        print('DESTINASI_MANUSKRIP_TIDAK_SAH: gunakan 07_ARTIFAK/30_TERBITAN/*.md');return 2
    senarai_laluan_fail = keluaran.with_suffix(keluaran.suffix + '.senarai.yaml')
    if keluaran.exists() or senarai_laluan_fail.exists():
        print(f"Tidak boleh menulis ganti keluaran atau senarai sedia ada: {keluaran} / {senarai_laluan_fail}")
        return 1
    senarai_2 = {
        'id_bina': keluaran.stem, 'profil': args.profil,
        'masa_dicipta': datetime.now(timezone.utc).isoformat(),
        'senarai_sumber': [
            {'laluan_fail': laluan_fail.relative_to(AKAR).as_posix(), 'id_dokumen': data['id_dokumen'], 'versi': data['versi'], 'sha256_bagi_sebelum_penguncian_muatan': data["sha256"]}
            for laluan_fail, data in rekod_3
        ],
        'deterministik_urutan': [data['id_dokumen'] for _laluan_fail, data in rekod_3],
        'kandungan_sha256': nilai_cincangan, 'keluaran_laluan_fail': str(keluaran),
    }
    urus_fail({relatif(keluaran):teks_yang_diolah,relatif(senarai_laluan_fail):yaml_tekal(senarai_2)},baharu=(relatif(keluaran),relatif(senarai_laluan_fail)))
    print(f"Menulis: {keluaran}")
    print(f"Senarai: {senarai_laluan_fail}")
    return 0


def utama():
    with kunci_projek():return _utama()


if __name__ == "__main__":
    sys.exit(utama())
