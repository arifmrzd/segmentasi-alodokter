"""Cache Streamlit di atas core.clustering dan konteks analisis yang dipakai semua halaman."""
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
import streamlit as st

from core import clustering as C
from core import data
from core.thesis import DEFAULTS, K_RANGE, N_STABILITY, SEED, STABILITY_FRACTION

_SETTING_KEYS = ("space", "min_df", "explore", "metric", "method", "p", "cut_mode", "k", "min_pct", "max_pct")


@dataclass(frozen=True)
class Settings:
    space: str
    min_df: int
    explore: bool
    metric: str
    method: str
    p: float
    cut_mode: str
    k: int
    height: float | None
    min_pct: float
    max_pct: float

    @property
    def config(self) -> tuple[str, str]:
        return self.metric, self.method

    def differences(self) -> list[str]:
        names = {"space": "ruang fitur", "min_df": "min_df", "metric": "ukuran jarak", "method": "linkage",
                 "cut_mode": "cara memotong", "k": "jumlah cluster", "min_pct": "batas terkecil",
                 "max_pct": "batas terbesar"}
        return [names[k] for k in names if getattr(self, k) != DEFAULTS[k]]


def thesis_settings() -> Settings:
    return Settings(height=None, **{k: DEFAULTS[k] for k in _SETTING_KEYS})


@dataclass
class Analysis:
    settings: Settings
    data_key: str
    is_thesis_data: bool
    df: pd.DataFrame
    features: C.Features
    V: np.ndarray
    variance: float | None
    D: np.ndarray
    Z: np.ndarray
    k: int
    labels: np.ndarray            # 1..k, cluster 1 terbesar
    silhouette: float
    sizes: dict
    threshold: float
    notes: list = field(default_factory=list)

    @property
    def same_as_thesis(self) -> bool:
        return self.is_thesis_data and not self.settings.differences()


@st.cache_resource(show_spinner=False, max_entries=6)
def features(data_key: str, min_df: int, _texts: tuple) -> C.Features:
    return C.tfidf(list(_texts), min_df)


@st.cache_resource(show_spinner=False, max_entries=10)
def vectors(data_key: str, min_df: int, space: str, _texts: tuple):
    F = features(data_key, min_df, _texts)
    return C.reduce(F.X[F.kept], space, SEED)


@st.cache_resource(show_spinner=False, max_entries=10)
def distances(data_key: str, min_df: int, space: str, metric: str, p: float, _texts: tuple) -> np.ndarray:
    V, _ = vectors(data_key, min_df, space, _texts)
    return C.distance_matrix(V, metric, p)


@st.cache_resource(show_spinner=False, max_entries=24)
def tree(data_key: str, min_df: int, space: str, metric: str, p: float, method: str, _texts: tuple) -> np.ndarray:
    V, _ = vectors(data_key, min_df, space, _texts)
    return C.build_linkage(V, metric, method, p)


@st.cache_data(show_spinner=False, max_entries=12)
def thesis_grid(data_key: str, min_df: int, space: str, min_pct: float, max_pct: float, _texts: tuple) -> pd.DataFrame:
    D = {m: distances(data_key, min_df, space, m, 3.0, _texts) for m in ("euclidean", "cosine")}
    Z = {cfg: tree(data_key, min_df, space, cfg[0], 3.0, cfg[1], _texts) for cfg in C.THESIS_CONFIGS}
    return C.evaluate(D, Z, K_RANGE, min_pct, max_pct, space)


@st.cache_data(show_spinner=False, max_entries=8)
def explore_grid(data_key: str, min_df: int, space: str, p: float, k: int, min_pct: float, max_pct: float,
                 _texts: tuple) -> pd.DataFrame:
    D, Z = {}, {}
    for metric in C.METRICS:
        D[metric] = distances(data_key, min_df, space, metric, p, _texts)
        for method in C.allowed_methods(metric, True):
            Z[(metric, method)] = tree(data_key, min_df, space, metric, p, method, _texts)
    return C.evaluate(D, Z, [k], min_pct, max_pct, space)


@st.cache_data(show_spinner=False, max_entries=8)
def stability(data_key: str, min_df: int, space: str, metric: str, p: float, method: str, k: int,
              _texts: tuple) -> np.ndarray:
    V, _ = vectors(data_key, min_df, space, _texts)
    labels = C.cut_k(tree(data_key, min_df, space, metric, p, method, _texts), k)
    return C.stability(V, metric, method, k, labels, N_STABILITY, STABILITY_FRACTION, SEED, p)


def current_data() -> tuple[str, pd.DataFrame, list[str]]:
    src = st.session_state.get("upload_df")
    if st.session_state.get("set_source", "skripsi") == "unggah" and src is not None:
        return st.session_state["upload_key"], src, st.session_state.get("upload_notes", [])
    return "skripsi", data.load_clean(), []


def texts_of(df: pd.DataFrame) -> tuple:
    return tuple(df["ulasan_bersih"].astype(str))


class NoFeatures(Exception):
    """Teks tidak menghasilkan cukup fitur TF-IDF untuk dianalisis."""


def run(settings: Settings, data_key: str, df: pd.DataFrame, notes: list | None = None) -> Analysis:
    texts = texts_of(df)
    try:
        F = features(data_key, settings.min_df, texts)
    except ValueError as e:
        if "no terms remain" not in str(e):
            raise
        F = None
    if F is None or len(F.terms) < 2 or len(F.kept) < 3:
        raise NoFeatures(f"Dengan min_df = {settings.min_df}, teks hampir tidak menghasilkan kata yang muncul di "
                         f"minimal {settings.min_df} ulasan, jadi tidak ada fitur untuk dikelompokkan.")
    notes = list(notes or [])
    if len(F.kept) < len(df):
        notes.append(f"{len(df) - len(F.kept):,} ulasan tidak punya fitur setelah min_df dan dilewati.")
        df = df.iloc[F.kept].reset_index(drop=True)
    V, var = vectors(data_key, settings.min_df, settings.space, texts)
    D = distances(data_key, settings.min_df, settings.space, settings.metric, settings.p, texts)
    Z = tree(data_key, settings.min_df, settings.space, settings.metric, settings.p, settings.method, texts)
    n = Z.shape[0] + 1
    if settings.cut_mode == "height" and settings.height is not None:
        k = max(1, min(C.k_for_height(Z, settings.height), n))
        threshold = float(settings.height)
    else:
        k = min(settings.k, n - 1)
        threshold = C.cut_threshold(Z, k) if k >= 2 else float(Z[-1, 2])
    raw = C.cut_k(Z, k)
    labels = C.order_by_size(raw)
    sil = C.silhouette(D, labels)
    sizes = C.size_check(labels, settings.min_pct, settings.max_pct)
    return Analysis(settings=settings, data_key=data_key, is_thesis_data=data_key == "skripsi", df=df,
                    features=F, V=V, variance=var, D=D, Z=Z, k=k, labels=labels, silhouette=sil, sizes=sizes,
                    threshold=threshold, notes=notes)


def settings_from_state() -> Settings:
    s = st.session_state
    return Settings(space=s["set_space"], min_df=int(s["set_min_df"]), explore=bool(s["set_explore"]),
                    metric=s["set_metric"], method=s["set_method"], p=float(s["set_p"]),
                    cut_mode=s["set_cut_mode"], k=int(s["set_k"]), height=s.get("set_height"),
                    min_pct=float(s["set_min_pct"]), max_pct=float(s["set_max_pct"]))


def try_current() -> Analysis | None:
    """Seperti current(), tetapi mengembalikan None bila data tidak bisa dianalisis."""
    try:
        key, df, notes = current_data()
        return run(settings_from_state(), key, df, notes)
    except NoFeatures:
        return None


def current() -> Analysis:
    key, df, notes = current_data()
    try:
        return run(settings_from_state(), key, df, notes)
    except NoFeatures as e:
        hint = ("Pastikan kolom teks bersih yang dipilih di Lanjutan berisi teks hasil praproses (bukan ID atau "
                "tanggal), atau turunkan min_df." if key != "skripsi" else "Turunkan min_df.")
        st.error(f"{e} {hint}")
        st.stop()


def thesis_run() -> Analysis:
    return run(thesis_settings(), "skripsi", data.load_clean())
