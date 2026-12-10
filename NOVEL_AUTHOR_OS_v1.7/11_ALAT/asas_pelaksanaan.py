#!/usr/bin/env python3
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import argparse
import sys
import os
import re
import tempfile
from typing import Any
from collections import OrderedDict

import yaml


AKAR = Path(__file__).resolve().parents[1]


class KegagalanPelaksanaan(RuntimeError):
    'Kegagalan masa larian SISTEM Pengarang terkawal dengan kod stabil.'

    def __init__(self, kod: str, mesej: str):
        super().__init__(f"{kod}: {mesej}")
        self.kod = kod
        self.mesej = mesej


def waktu_utc_semasa() -> str:
    return datetime.now(timezone.utc).isoformat()


def laluan_selamat(relatif_atau_mutlak: str | Path, *, must_exist: bool = False) -> Path:
    calon = Path(relatif_atau_mutlak)
    diselesaikan = calon.resolve() if calon.is_absolute() else (AKAR / calon).resolve()
    if diselesaikan != AKAR and AKAR not in diselesaikan.parents:
        raise KegagalanPelaksanaan('LALUAN_FAIL_DI_LUAR_PROJEK', str(relatif_atau_mutlak))
    if must_exist and not diselesaikan.exists():
        raise KegagalanPelaksanaan('LALUAN_FAIL_TIDAK_DITEMUI', diselesaikan.relative_to(AKAR).as_posix())
    return diselesaikan


def relatif(laluan_fail: str | Path) -> str:
    return laluan_selamat(laluan_fail).relative_to(AKAR).as_posix()


class PenghuraiYAMLKetat(yaml.SafeLoader):
    pass

def _pemetaan_ketat(loader, node, deep=False):
    hasil = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, (str, int, float, bool, type(None))) or key in hasil:
            raise ValueError(f'Kunci tidak sah/pendua pada baris {key_node.start_mark.line + 1}: {key!r}')
        hasil[key] = loader.construct_object(value_node, deep=deep)
    return hasil

PenghuraiYAMLKetat.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _pemetaan_ketat)

def hurai_yaml_ketat(teks: str) -> Any:
    if len(teks) > 5_000_000:
        raise KegagalanPelaksanaan('YAML_TERLALU_BESAR', str(len(teks)))
    try:
        for token in yaml.scan(teks):
            if isinstance(token, (yaml.tokens.AliasToken, yaml.tokens.AnchorToken)):
                raise ValueError('Alias dan sauh YAML tidak dibenarkan pada sempadan pelaksanaan')
        return yaml.load(teks, Loader=PenghuraiYAMLKetat)
    except Exception as exc:
        raise KegagalanPelaksanaan('YAML_TIDAK_SAH', str(exc)) from exc

_cache_yaml = OrderedDict()
_cache_bytes = 0

def baca_yaml(laluan_fail: str | Path) -> Any:
    global _cache_bytes
    from storan_berjurnal import kunci_projek
    with kunci_projek():
        sasaran = laluan_selamat(laluan_fail, must_exist=True)
        raw=sasaran.read_bytes();digest=sha256(raw).hexdigest()
        key=(str(sasaran),digest)
        if key in _cache_yaml:
            _cache_yaml.move_to_end(key)
            return deepcopy(_cache_yaml[key][0])
        data=hurai_yaml_ketat(raw.decode('utf-8'))
        # Had 8 MiB bait sumber / 64 entri; tiada cache berasaskan cap masa sahaja.
        while _cache_yaml and (_cache_bytes+len(raw)>8_388_608 or len(_cache_yaml)>=64):
            _,(_,size)=_cache_yaml.popitem(last=False);_cache_bytes-=size
        if len(raw)<=8_388_608:
            _cache_yaml[key]=(deepcopy(data),len(raw));_cache_bytes+=len(raw)
        return data


class PenulisYAML(yaml.SafeDumper):
    def ignore_aliases(self, data): return True

def yaml_tekal(data: Any) -> str:
    return yaml.dump(data, Dumper=PenulisYAML, sort_keys=True, allow_unicode=True, width=120)


def tulis_teks_secara_atom(laluan_fail: str | Path, text: str, *, refuse_overwrite: bool = False) -> Path:
    from storan_berjurnal import atom_teks
    return atom_teks(laluan_fail, text, refuse_overwrite=refuse_overwrite)


def tulis_yaml_secara_atom(laluan_fail: str | Path, data: Any, *, refuse_overwrite: bool = False) -> Path:
    return tulis_teks_secara_atom(
        laluan_fail,
        yaml.dump(data, Dumper=PenulisYAML, sort_keys=False, allow_unicode=True, width=120),
        refuse_overwrite=refuse_overwrite,
    )


def cincangan_sha256_bait(muatan: bytes) -> str:
    return sha256(muatan).hexdigest()


def cincangan_sha256_teks(text: str) -> str:
    return cincangan_sha256_bait(text.encode("utf-8"))


def cincangan_sha256_fail(laluan_fail: str | Path) -> str:
    from storan_berjurnal import kunci_projek
    with kunci_projek():
        return cincangan_sha256_bait(laluan_selamat(laluan_fail, must_exist=True).read_bytes())


PERKATAAN_CORAK = re.compile(r"[^\W_]+(?:[’'-][^\W_]+)*", re.UNICODE)


def kira_perkataan(text: str) -> int:
    return len(PERKATAAN_CORAK.findall(text))


def kira_unit(text: str, unit: str) -> tuple[int, bool]:
    normalisasi = unit.upper()
    if normalisasi == 'PERKATAAN':
        return kira_perkataan(text), False
    if normalisasi == 'AKSARA':
        return len(text), False
    if normalisasi == 'TOKEN':
        # Token dikira mengikut pembekal. Penghampiran ini tidak pernah diterima untuk pintu token yang ketat.
        return max(1, (len(text) + 3) // 4), True
    raise KegagalanPelaksanaan('TIDAK_DIKETAHUI_HAD_UNIT', unit)


def baca_medan_bersarang(data: Any, dititik_laluan_fail: str, default: Any = None) -> Any:
    semasa = data
    if dititik_laluan_fail in {"", ".", None}:
        return semasa
    for bahagian_tunggal in str(dititik_laluan_fail).split("."):
        if isinstance(semasa, dict) and bahagian_tunggal in semasa:
            semasa = semasa[bahagian_tunggal]
        elif isinstance(semasa, list) and bahagian_tunggal.isdigit() and int(bahagian_tunggal) < len(semasa):
            semasa = semasa[int(bahagian_tunggal)]
        else:
            return default
    return semasa


def tetapkan_medan_bersarang(data: Any, dititik_laluan_fail: str, nilai_2: Any) -> Any:
    bahagian = dititik_laluan_fail.split(".")
    if not bahagian or not bahagian[0]:
        raise KegagalanPelaksanaan('TIDAK_SAH_JSON_LALUAN_FAIL', dititik_laluan_fail)
    semasa = data
    for bahagian_tunggal in bahagian[:-1]:
        if not isinstance(semasa, dict):
            raise KegagalanPelaksanaan('JSON_LALUAN_FAIL_JENIS_KONFLIK', dititik_laluan_fail)
        semasa = semasa.setdefault(bahagian_tunggal, {})
    if not isinstance(semasa, dict):
        raise KegagalanPelaksanaan('JSON_LALUAN_FAIL_JENIS_KONFLIK', dititik_laluan_fail)
    semasa[bahagian[-1]] = deepcopy(nilai_2)
    return data


def padat_data(nilai_2: Any) -> Any:
    if isinstance(nilai_2, dict):
        hasil = {}
        for key, butiran_2 in nilai_2.items():
            padat = padat_data(butiran_2)
            if padat not in (None, {}, []):
                hasil[key] = padat
        return hasil
    if isinstance(nilai_2, list):
        return [padat for butiran_2 in nilai_2 if (padat := padat_data(butiran_2)) not in (None, {}, [])]
    return nilai_2


def cincangan_json(data: Any) -> str:
    dikodkan = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return cincangan_sha256_teks(dikodkan)


def pengenal_ringkas(nilai_2: str) -> str:
    normalisasi = re.sub(r"[^A-Za-z0-9_-]+", "-", nilai_2.strip()).strip("-")
    if not normalisasi:
        raise KegagalanPelaksanaan('TIDAK_SAH_PENGENALPASTI', nilai_2)
    return normalisasi.upper()



def bahasa_mesej_argumen(teks):
    """Terjemahkan mesej yang dibina oleh pustaka baris perintah."""
    tetap = {
        "usage: ": "Penggunaan: ",
        "the following arguments are required: ": "Argumen berikut diperlukan: ",
        "unrecognized arguments: ": "Argumen tidak dikenali: ",
        "invalid choice: ": "Pilihan tidak sah: ",
        "choose from ": "pilih daripada ",
        "expected one argument": "satu nilai diperlukan",
        "expected at least one argument": "sekurang-kurangnya satu nilai diperlukan",
        "one of the arguments ": "salah satu argumen ",
        " is required": " diperlukan",
        "not allowed with argument ": "tidak boleh digunakan bersama argumen ",
        "argument ": "argumen ",
    }
    for frasa_asal, terjemahan in tetap.items():
        teks = teks.replace(frasa_asal, terjemahan)
    return teks


class PenghuraiArahan(argparse.ArgumentParser):
    """Bantuan bahasa Melayu bagi perintah utama dan setiap subperintah."""

    def __init__(self, *kedudukan, **pilihan):
        pilihan["add_help"] = False
        super().__init__(*kedudukan, **pilihan)
        self._positionals.title = "Argumen mengikut kedudukan"
        self._optionals.title = "Pilihan"
        self.add_argument("-h", "--bantuan", action="help", help="Paparkan bantuan dan keluar.")
        self.add_argument("--help", action="help", help=argparse.SUPPRESS)

    def format_usage(self):
        return bahasa_mesej_argumen(super().format_usage())

    def format_help(self):
        return bahasa_mesej_argumen(super().format_help())

    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(2, f"{self.prog}: ralat: {bahasa_mesej_argumen(message)}\n")
