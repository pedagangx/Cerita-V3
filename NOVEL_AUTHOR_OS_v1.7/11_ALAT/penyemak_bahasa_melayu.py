#!/usr/bin/env python3
from __future__ import annotations

from asas_pelaksanaan import PenghuraiArahan
from pathlib import Path
import re

from asas_pelaksanaan import KegagalanPelaksanaan, tulis_yaml_secara_atom, kira_perkataan, baca_medan_bersarang, cincangan_json, baca_yaml, relatif, laluan_selamat, cincangan_sha256_fail, waktu_utc_semasa


DILINDUNGI_CORAK = [
    re.compile(r"\[\[(?:DIALEK|PERALIHAN_BAHASA|NAMA|PETIKAN)(?::[^\]]+)?\]\].*?\[\[/[^\]]+\]\]", re.DOTALL),
    re.compile(r"“.*?”", re.DOTALL),
    re.compile(r'".*?"', re.DOTALL),
]


def lindungi_bahagian_khas(text: str) -> str:
    bertopeng = text
    for corak in DILINDUNGI_CORAK:
        # Larian ruang itu sendiri kelihatan seperti kesilapan tipografi. Memelihara
        # sempadan garis sambil menggantikan kandungan yang dilindungi dengan glif lengai.
        bertopeng = corak.sub(
            lambda padanan_3: "".join("\n" if watak == "\n" else "¤" for watak in padanan_3.group(0)),
            bertopeng,
        )
    return bertopeng


def ekstrak_teks(laluan_fail: str, medan: str | None) -> str:
    sasaran = laluan_selamat(laluan_fail, must_exist=True)
    if sasaran.suffix.lower() in {".yaml", ".yml"}:
        data = baca_yaml(laluan_fail)
        calon_2 = [medan] if medan else ['kandungan.prosa', 'kandungan.segmen_prosa', 'prosa']
        for calon in calon_2:
            if calon and (nilai_2 := baca_medan_bersarang(data, calon)):
                return str(nilai_2)
        raise KegagalanPelaksanaan('PROSA_MEDAN_TIDAK_DITEMUI', laluan_fail)
    return sasaran.read_text(encoding="utf-8")


def jalankan_melayu_jaminan_mutu(laluan_fail: str, medan: str | None = None) -> dict:
    text = ekstrak_teks(laluan_fail, medan)
    penceritaan = lindungi_bahagian_khas(text)
    dapatan = []

    def tambah(id_semak: str, tahap_keseriusan: str, mesej: str, padanan_4: list[str] | None = None):
        dapatan.append({'id_semak': id_semak, 'tahap_keseriusan': tahap_keseriusan, 'mesej': mesej, 'padanan': padanan_4 or []})

    if not text.strip():
        tambah('KOSONG_TEKS', 'GAGAL', "Teks kosong.")
    if re.search(r"[ \t]{2,}", penceritaan):
        tambah('DIULANG_DALAM_TALIAN_RUANG', 'AMARAN', 'Ruang berulang ditemui di luar bahagian terlindung.')
    tanda_baca = re.findall(r"\s+[,.!?;:]", penceritaan)
    if tanda_baca:
        tambah('RUANG_SEBELUM_TANDA_BACA', 'GAGAL', "Ruang sebelum tanda baca.", tanda_baca[:10])
    diulang = re.findall(r"\b([^\W_]{3,})\s+\1\b", penceritaan, flags=re.IGNORECASE | re.UNICODE)
    if diulang:
        tambah('TIDAK_SENGAJA_PERKATAAN_PENDUA', 'AMARAN', "Perkataan berturut-turut berulang.", diulang[:10])
    inggeris_penanda = re.findall(r"\b(?:however|therefore|basically|actually|meanwhile|suddenly)\b", penceritaan, flags=re.IGNORECASE)
    if inggeris_penanda:
        tambah('PENANDA_BAHASA_INGGERIS_DALAM_PENCERITAAN', 'AMARAN', "Penanda bahasa Inggeris ditemui dalam narator baku.", inggeris_penanda[:10])
    ayat = [butiran_2.strip() for butiran_2 in re.split(r"(?<=[.!?])\s+", penceritaan) if butiran_2.strip()]
    panjang_ayat = [kira_perkataan(butiran_2) for butiran_2 in ayat if kira_perkataan(butiran_2) > 60]
    if panjang_ayat:
        tambah('SANGAT_PANJANG_AYAT', 'AMARAN', "Ayat melebihi 60 patah perkataan; semak kejelasan.", [str(butiran_2) for butiran_2 in panjang_ayat[:10]])
    terus_terjemahan = re.findall(r"\b(?:pada penghujung hari|membuat rasa|mengambil tempat)\b", penceritaan, flags=re.IGNORECASE)
    if terus_terjemahan:
        tambah('MUNGKIN_TERUS_TERJEMAHAN', 'AMARAN', "Frasa berpotensi terjemahan langsung; semak konteks DBP.", terus_terjemahan[:10])
    rules=baca_yaml('06_BAHAN_RUJUKAN/BAHASA/PERATURAN_BAKU_V16.yaml')['peraturan']
    for rule in rules:
        matches=list(re.finditer(rule['corak'],penceritaan,flags=re.IGNORECASE))
        if matches:
            tambah(rule['id'],'GAGAL',rule['sebab'],[m.group(0) for m in matches[:10]])
            dapatan[-1].update(sumber=rule['sumber'],cadangan=rule['cadangan'],skop='NARATIF',kedudukan=[{'mula':m.start(),'tamat':m.end()} for m in matches[:10]])
    from kraf_rc2 import irama_perenggan
    kelompok=irama_perenggan(penceritaan.replace('¤',' '))
    if kelompok:
        tambah('IRAMA_BERPOTONG','AMARAN','Semak sama ada hentakan disengajakan. Sambung pemerhatian dengan tindakan atau akibat jika sesuai.',kelompok)
    from pelaksana_audit_mutu import ukur_irama
    diagnostik_irama = ukur_irama(penceritaan.replace('¤', ' '))
    status = 'GAGAL' if any(butiran_2['tahap_keseriusan'] == 'GAGAL' for butiran_2 in dapatan) else 'AMARAN' if dapatan else 'LULUS'
    laporan = {
        'id_laporan': f"MELAYU-JAMINAN-MUTU-{Path(laluan_fail).stem}-{waktu_utc_semasa()}",
        'versi_skema': '1.5.0',
        'masa_dicipta': waktu_utc_semasa(),
        'laluan_masukan': relatif(laluan_fail),
        'masukan_sha256': cincangan_sha256_fail(laluan_fail),
        'medan': medan,
        "status": status,
        'skop': 'SARINGAN_AWAL_PERLU_DISERTAI_SEMAKAN_BAHASA_DAN_PERTIMBANGAN_PENUTUR_JATI',
        'ukuran': {'perkataan': kira_perkataan(text), 'aksara': len(text), 'irama_naratif': diagnostik_irama},
        'dasar_dilindungi_bahagian': 'DIALEK_PERALIHAN_BAHASA_NAMA_DAN_PETIKAN_DIKECUALIKAN_DARIPADA_SEMAKAN_PENCERITA',
        'dapatan': dapatan,
        'wajib_manual_semakan': True,
        'pengesahan_dbp': 'TIDAK_DIDAKWA',
        'semakan_dialog': 'DIPISAHKAN_UNTUK_PENILAIAN_SUARA_DAN_PENUTUR',
        'ubah_automatik': False,
    }
    laporan['laporan_sha256'] = cincangan_json(laporan)
    return laporan


def utama() -> int:
    penghurai = PenghuraiArahan(description='Semak bahasa Melayu pencerita dengan melindungi dialog dan petikan khas.')
    penghurai.add_argument('masukan')
    penghurai.add_argument('--medan')
    penghurai.add_argument('--keluaran', required=True)
    args = penghurai.parse_args()
    try:
        laporan = jalankan_melayu_jaminan_mutu(args.masukan, args.medan)
        tulis_yaml_secara_atom(args.keluaran, laporan, refuse_overwrite=True)
    except KegagalanPelaksanaan as exc:
        print(str(exc))
        return 2
    print(relatif(args.keluaran))
    print(laporan["status"])
    return 0 if laporan["status"] == 'LULUS' else 3


if __name__ == "__main__":
    raise SystemExit(utama())
