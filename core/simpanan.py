"""Penyimpanan berkas unggahan halaman Pemetaan TAM.

Streamlit membuang isi file_uploader saat halaman berpindah atau dimuat ulang. Di localhost berkas ditulis ke folder
.simpanan/ sehingga bertahan setelah refresh dan restart. Di versi online berkas hanya disimpan di sesi pengunjung:
disk server dipakai bersama, jadi menulis ke sana akan memperlihatkan berkas ke pengunjung lain.
"""
import shutil
from pathlib import Path
from urllib.parse import urlsplit

import streamlit as st

from core import tam
from core.thesis import KODE_DISKUSI

PENGKODE, KUNCI = "pengkode", "kunci"
_ROOT = Path(__file__).resolve().parent.parent / ".simpanan"


def is_local() -> bool:
    return urlsplit(st.context.url or "").hostname in ("localhost", "127.0.0.1", "::1")


def load(group: str) -> dict[str, bytes]:
    """Berkas tersimpan {nama: isi}, urut nama; kosong bila belum ada."""
    if is_local():
        return {p.name: p.read_bytes() for p in sorted((_ROOT / group).glob("*"))}
    return st.session_state.get(f"simpanan_{group}", {})


def save(group: str, files: dict[str, bytes]) -> None:
    clear(group)
    if is_local():
        folder = _ROOT / group
        folder.mkdir(parents=True, exist_ok=True)
        for name, raw in files.items():
            (folder / Path(name).name).write_bytes(raw)
    else:
        st.session_state[f"simpanan_{group}"] = dict(sorted(files.items()))


def clear(group: str) -> None:
    if is_local():
        shutil.rmtree(_ROOT / group, ignore_errors=True)
    else:
        st.session_state.pop(f"simpanan_{group}", None)


def dominant() -> dict[int, str]:
    """Konstruk dominan per cluster dari berkas tersimpan; kosong bila pengkode atau kunci belum lengkap."""
    sheets, key = load(PENGKODE), load(KUNCI)
    if not sheets or not key:
        return {}
    res = tam.agreement({name: tam.read_coder_sheet(raw) for name, raw in sheets.items()})
    if res["complete"].empty:
        return {}
    final, _ = tam.apply_discussion(res["complete"], KODE_DISKUSI)
    prop = tam.proportion_by_cluster(final, tam.read_key_sheet(next(iter(key.values()))))
    return {} if prop.empty else tam.dominant(prop)
