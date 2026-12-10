#!/usr/bin/env python3
from __future__ import annotations

import re

from asas_pelaksanaan import PenghuraiArahan
from pathlib import Path
from typing import Any

from asas_pelaksanaan import KegagalanPelaksanaan, tulis_yaml_secara_atom, baca_medan_bersarang, cincangan_json, baca_yaml, relatif, laluan_selamat, cincangan_sha256_fail, waktu_utc_semasa



def ayat_naratif(teks: str) -> list[str]:
    """Pecahkan prosa kepada ayat naratif sahaja — tajuk dan dialog dibuang."""
    teks = re.sub(r'^\s*#.*$', '', teks, flags=re.M)
    teks = re.sub(r'\*\*\([^)]*\)\*\*', ' ', teks)
    teks = re.sub(r'\*\([^)]*\)\*', ' ', teks)
    teks = re.sub(r'\u201c[^\u201d]*\u201d', ' ', teks)
    teks = re.sub(r'"[^"]*"', ' ', teks)
    bahagian = re.split(r'(?<=[.!?\u2026])\s+', teks)
    return [b.strip() for b in bahagian if b.strip()]


def ukur_irama(teks: str) -> dict[str, Any]:
    ayat = ayat_naratif(teks)
    panjang = [len(a.split()) for a in ayat]
    n = len(panjang)
    if n == 0:
        return {'bilangan_ayat': 0}
    tersusun = sorted(panjang)
    median = tersusun[n // 2] if n % 2 else (tersusun[n // 2 - 1] + tersusun[n // 2]) / 2
    pendek = sum(1 for x in panjang if x <= 3)
    larian = terbaik = 0
    for x in panjang:
        larian = larian + 1 if x <= 3 else 0
        terbaik = max(terbaik, larian)
    return {
        'bilangan_ayat': n,
        'median_patah': median,
        'nisbah_ayat_pendek': pendek / n,
        'larian_pendek_maksimum': terbaik,
        'ayat_terpanjang': max(panjang),
    }


TIADA = object()


def penguraian_bukti(senarai_nilai: list[str]) -> dict[str, str]:
    bukti = {}
    for nilai_2 in senarai_nilai:
        if "=" not in nilai_2:
            raise KegagalanPelaksanaan('TIDAK_SAH_BUKTI_HUJAH', nilai_2)
        key, laluan_fail = nilai_2.split("=", 1)
        bukti[key] = laluan_fail
    return bukti


def status_laporan(laluan_fail: str) -> str | None:
    data = baca_yaml(laluan_fail)
    return data.get("status") if isinstance(data, dict) else None


def nilai(
    check: dict[str, Any],
    subjek: Any,
    bukti: dict[str, str],
    perakuan: dict[str, Any],
    subjek_laluan_fail: str,
    subjek_sha256: str,
) -> tuple[bool | None, str]:
    jenis = check['jenis']
    if jenis == 'MANUAL_PERAKUAN':
        nilai_2 = perakuan.get(check['id_semak'])
        return (True, 'terbukti') if nilai_2 is True else (None, 'Ujian manual diperlukan')
    if jenis.startswith('BUKTI_'):
        key = check['bukti']
        laluan_fail = bukti.get(key)
        if not laluan_fail:
            return None, f"tiada bukti {key}"
        sasaran = laluan_selamat(laluan_fail)
        if not sasaran.exists():
            return False, f"fail bukti tidak ditemui: {laluan_fail}"
        if jenis == 'BUKTI_FAIL': return True, relatif(laluan_fail)
        if jenis == 'BUKTI_FAIL_CINCANGAN': return True, cincangan_sha256_fail(laluan_fail)
        if jenis == 'BUKTI_LAPORAN_LULUS':
            laporan = baca_yaml(laluan_fail) or {}
            sebenar = laporan.get("status")
            if sebenar != 'LULUS':
                return False, f"laporan status {sebenar}"
            didakwa_tandatangan = laporan.get('laporan_sha256')
            laporan_tidak_ditandatangani = dict(laporan)
            laporan_tidak_ditandatangani.pop('laporan_sha256', None)
            if not didakwa_tandatangan or didakwa_tandatangan != cincangan_json(laporan_tidak_ditandatangani):
                return False, 'tandatangan laporan hilang atau tidak sah'
            if check.get('terikat_ke_subjek'):
                terikat_laluan_fail = laporan.get('subjek_laluan_fail') or laporan.get('laluan_masukan')
                terikat_cincangan = laporan.get('subjek_sha256') or laporan.get('masukan_sha256')
                if terikat_laluan_fail != relatif(subjek_laluan_fail):
                    return False, f"Laluan subjek laporan {terikat_laluan_fail!r} != {relatif(subjek_laluan_fail)!r}"
                if terikat_cincangan != subjek_sha256:
                    return False, 'Nilai cincangan subjek dalam laporan tidak sepadan dengan fail semasa.'
            return True, f"laporan status {sebenar}"
    sebenar = baca_medan_bersarang(subjek, check.get('laluan_fail', ""), TIADA)
    if jenis == 'MEDAN_HADIR': return sebenar is not TIADA, f"sebenar={sebenar!r}"
    if jenis == 'MEDAN_TIDAK_KOSONG': return sebenar not in (TIADA, None, "", [], {}), f"sebenar={sebenar!r}"
    if jenis == 'MEDAN_SAMA': return sebenar == check.get('dijangka'), f"sebenar={sebenar!r}"
    if jenis == 'MEDAN_DALAM': return sebenar in check.get('dijangka', []), f"sebenar={sebenar!r}"
    if jenis == 'MEDAN_GTE': return sebenar is not TIADA and sebenar >= check.get('dijangka'), f"sebenar={sebenar!r}"
    if jenis == 'SENARAI_MIN': return isinstance(sebenar, list) and len(sebenar) >= int(check["minimum"]), f"panjang={len(sebenar) if isinstance(sebenar, list) else 'tidak-senarai'}"
    if jenis == 'SENARAI_MAKSIMUM': return isinstance(sebenar, list) and len(sebenar) <= int(check['maksimum']), f"panjang={len(sebenar) if isinstance(sebenar, list) else 'tidak-senarai'}"
    if jenis == 'IRAMA_AYAT':
        ukuran = ukur_irama(sebenar if isinstance(sebenar, str) else '')
        if not ukuran.get('bilangan_ayat'):
            return False, 'tiada ayat naratif untuk diukur'
        butiran = (f"ayat={ukuran['bilangan_ayat']} median={ukuran['median_patah']} "
                   f"nisbah_pendek={ukuran['nisbah_ayat_pendek']:.1%} "
                   f"larian_pendek={ukuran['larian_pendek_maksimum']} "
                   f"terpanjang={ukuran['ayat_terpanjang']}")
        # Irama ialah diagnostik editorial. Tiada sasaran angka yang menggagalkan prosa.
        if ukuran['median_patah'] < 15 or ukuran['median_patah'] > 26:
            butiran += ' | semak bacaan kuat dan sebab pilihan rentak'
        return True, butiran
    if jenis == 'WAJIB_TIADA_BELUM_DIPUTUSKAN':
        return 'WAJIB_BELUM_DIPUTUSKAN' not in str(subjek), 'belum diputuskan penanda imbas'
    raise KegagalanPelaksanaan('TIDAK_DIKETAHUI_MUTU_SEMAK_JENIS', jenis)


def jalankan_mutu_audit(id_proses: str, subjek_laluan_fail: str, bukti: dict[str, str], perakuan_laluan_fail: str | None = None) -> dict[str, Any]:
    matriks = baca_yaml('00_KAWALAN/MATRIKS_SYARAT_MUTU.yaml')
    proses = matriks.get('proses', {}).get(id_proses)
    if not proses:
        raise KegagalanPelaksanaan('MUTU_PROSES_TIDAK_DITEMUI', id_proses)
    subjek_fail = laluan_selamat(subjek_laluan_fail, must_exist=True)
    subjek = baca_yaml(subjek_fail) if subjek_fail.suffix.lower() in {".yaml", ".yml"} else {'teks': subjek_fail.read_text(encoding="utf-8")}
    perakuan = baca_yaml(perakuan_laluan_fail) if perakuan_laluan_fail else {}
    senarai_hasil = []
    semasa_subjek_cincangan = cincangan_sha256_fail(subjek_fail)
    for check in proses.get('semakan', []):
        lulus, butiran = nilai(
            check,
            subjek,
            bukti,
            perakuan or {},
            relatif(subjek_fail),
            semasa_subjek_cincangan,
        )
        if lulus is True:
            status = 'LULUS'
        elif lulus is None:
            status = 'DISEKAT'
        else:
            status = check.get('tahap_keseriusan', 'GAGAL')
        senarai_hasil.append({'id_semak': check['id_semak'], "status": status, 'jenis': check['jenis'], 'butiran': butiran})
    kira = {status.lower(): sum(1 for butiran_2 in senarai_hasil if butiran_2["status"] == status) for status in ['LULUS', 'AMARAN', 'GAGAL', 'DISEKAT']}
    keseluruhan = 'GAGAL' if kira['gagal'] else 'DISEKAT' if kira['disekat'] else 'AMARAN' if kira['amaran'] else 'LULUS'
    laporan = {
        'id_audit': f"AUDIT-{id_proses}-{waktu_utc_semasa()}",
        'versi_skema': '1.5.0',
        'id_proses': id_proses,
        'keterangan': proses['keterangan'],
        'subjek_laluan_fail': relatif(subjek_laluan_fail),
        'subjek_sha256': semasa_subjek_cincangan,
        'masa_dicipta': waktu_utc_semasa(),
        "status": keseluruhan,
        'ringkasan': kira,
        'semakan': senarai_hasil,
        'bukti': {
            key: {'laluan_fail': relatif(laluan_fail), "sha256": cincangan_sha256_fail(laluan_fail)}
            for key, laluan_fail in bukti.items()
            if laluan_selamat(laluan_fail).exists()
        },
        'perakuan': perakuan or {},
    }
    laporan['laporan_sha256'] = cincangan_json(laporan)
    return laporan


def utama() -> int:
    penghurai = PenghuraiArahan(description='Semak bukti dan mutu bagi satu proses dalam Sistem Pengarang Novel.')
    penghurai.add_argument('id_proses')
    penghurai.add_argument('subjek')
    penghurai.add_argument('--bukti', action="append", default=[])
    penghurai.add_argument('--perakuan')
    penghurai.add_argument('--keluaran', required=True)
    args = penghurai.parse_args()
    try:
        laporan = jalankan_mutu_audit(args.id_proses, args.subjek, penguraian_bukti(args.bukti), args.perakuan)
        tulis_yaml_secara_atom(args.keluaran, laporan, refuse_overwrite=True)
    except KegagalanPelaksanaan as exc:
        print(str(exc))
        return 2
    print(relatif(args.keluaran))
    print(laporan["status"])
    return 0 if laporan["status"] == 'LULUS' else 3


if __name__ == "__main__":
    raise SystemExit(utama())
