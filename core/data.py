"""Pemuatan data skripsi dan data unggahan."""
import hashlib
from pathlib import Path

import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
MAX_UPLOAD_ROWS = 4000   # AHC butuh matriks jarak n x n; di atas ini memori server gratis tidak cukup
MIN_ROWS = 30


@st.cache_data(show_spinner=False)
def load_clean() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "ulasan_bersih.csv", keep_default_na=False)


@st.cache_data(show_spinner=False)
def load_raw() -> pd.DataFrame:
    df = pd.read_csv(DATA_DIR / "ulasan_mentah.csv", keep_default_na=False)
    df["at"] = pd.to_datetime(df["at"], errors="coerce")
    return df


@st.cache_data(show_spinner=False)
def load_preprocessing() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "praproses.csv", keep_default_na=False)


def framework_image() -> Path:
    return DATA_DIR / "kerangka_penelitian.png"


@st.cache_data(show_spinner=False, max_entries=4)
def read_upload(name: str, raw: bytes) -> pd.DataFrame:
    from io import BytesIO
    if name.lower().endswith((".xlsx", ".xls")):
        return pd.read_excel(BytesIO(raw))
    return pd.read_csv(BytesIO(raw), sep=None, engine="python", keep_default_na=False)


def upload_key(raw: bytes) -> str:
    return "unggah-" + hashlib.md5(raw).hexdigest()[:12]


def same_as_thesis(df: pd.DataFrame) -> bool:
    """True bila teks bersih unggahan identik (isi dan urutan) dengan data skripsi, apa pun format filenya."""
    thesis = load_clean()["ulasan_bersih"].astype(str).str.strip()
    return len(df) == len(thesis) and df["ulasan_bersih"].tolist() == thesis.tolist()


def guess_column(cols, names, contains=()):
    low = {c.lower(): c for c in cols}
    for n in names:
        if n in low:
            return low[n]
    for c in cols:
        if any(s in c.lower() for s in contains):
            return c
    return None


def prepare_upload(df: pd.DataFrame, col_text: str, col_orig: str | None, col_score: str | None,
                   col_date: str | None) -> tuple[pd.DataFrame, list[str]]:
    """Menyamakan kolom unggahan dengan format data skripsi. Mengembalikan data dan catatan penyaringan."""
    notes = []
    out = pd.DataFrame({"ulasan_bersih": df[col_text].astype(str).str.strip()})
    out["content"] = df[col_orig].astype(str) if col_orig else out["ulasan_bersih"]
    out["score"] = pd.to_numeric(df[col_score], errors="coerce") if col_score else pd.NA
    out["at"] = df[col_date].astype(str) if col_date else ""
    out["reviewId"] = [f"baris-{i + 1}" for i in range(len(out))]
    kosong = out["ulasan_bersih"].isin(["", "nan", "None"])
    if kosong.any():
        notes.append(f"{int(kosong.sum()):,} baris dengan teks bersih kosong dilewati.")
    out = out[~kosong].reset_index(drop=True)
    if len(out) > MAX_UPLOAD_ROWS:
        notes.append(f"Hanya {MAX_UPLOAD_ROWS:,} baris pertama yang dianalisis dari {len(out):,} baris.")
        out = out.head(MAX_UPLOAD_ROWS)
    return out[["reviewId", "score", "at", "content", "ulasan_bersih"]], notes
