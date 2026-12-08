"""Kesepakatan pengodean TAM: Fleiss' kappa tiga pengkode dan kode akhir dengan suara terbanyak."""
from io import BytesIO
import numpy as np
import pandas as pd
from core.thesis import TAM_CODES

CODES = [c[0] for c in TAM_CODES]
UNRESOLVED = "Perlu diskusi"


def landis_koch(k: float) -> str:
    if k is None or np.isnan(k):
        return "tidak terdefinisi"
    if k < 0:
        return "Buruk (poor)"
    for lim, name in [(0.20, "Sedikit (slight)"), (0.40, "Cukup (fair)"), (0.60, "Sedang (moderate)"),
                      (0.80, "Substansial (substantial)")]:
        if k <= lim:
            return name
    return "Hampir sempurna (almost perfect)"


def read_coder_sheet(raw: bytes) -> pd.DataFrame:
    """Lembar Pengkode_n.xlsx: judul kolom No, Ulasan, Kode, Catatan (baris ke-3 pada berkas bawaan)."""
    grid = pd.read_excel(BytesIO(raw), sheet_name=0, header=None)
    def judul(v) -> str:   # "Kode ▾" pada desain lembar terbaru dibaca sebagai "kode"
        return str(v).replace("▾", "").strip().lower()

    head = next((i for i, row in grid.iterrows()
                 if {"no", "kode"} <= {judul(v) for v in row.values}), None)
    if head is None:
        raise ValueError("kolom 'No' dan 'Kode' tidak ditemukan")
    df = grid.iloc[head + 1:].copy()
    df.columns = [judul(v) for v in grid.iloc[head].values]
    df = df[pd.to_numeric(df["no"], errors="coerce").notna()]
    out = pd.DataFrame({"no": df["no"].astype(int), "kode": df["kode"].astype(str).str.strip().str.upper()})
    out.loc[~out["kode"].isin(CODES), "kode"] = ""
    return out


def read_key_sheet(raw: bytes) -> pd.DataFrame:
    df = pd.read_excel(BytesIO(raw), sheet_name=0)
    df.columns = [str(c).strip().lower() for c in df.columns]
    if not {"no", "cluster"} <= set(df.columns):
        raise ValueError("kolom 'no' dan 'cluster' tidak ditemukan")
    return df[["no", "cluster"]].astype({"no": int, "cluster": int})


def fleiss_kappa(table: np.ndarray) -> float:
    """table: baris = ulasan, kolom = kategori, isi = jumlah pengkode yang memilih kategori itu."""
    n_items, _ = table.shape
    r = table.sum(axis=1)[0]
    if n_items == 0 or r < 2:
        return float("nan")
    p_j = table.sum(axis=0) / (n_items * r)
    P_i = ((table ** 2).sum(axis=1) - r) / (r * (r - 1))
    P_bar, P_e = P_i.mean(), (p_j ** 2).sum()
    return float("nan") if np.isclose(P_e, 1) else float((P_bar - P_e) / (1 - P_e))


def agreement(coders: dict[str, pd.DataFrame]) -> dict:
    names = list(coders)
    merged = None
    for name in names:
        part = coders[name].rename(columns={"kode": name})
        merged = part if merged is None else merged.merge(part, on="no", how="outer")
    merged = merged.fillna("").sort_values("no").reset_index(drop=True)
    filled = {n: int((merged[n] != "").sum()) for n in names}
    complete = merged[(merged[names] != "").all(axis=1)].reset_index(drop=True)

    counts = np.array([[sum(row[n] == c for n in names) for c in CODES] for _, row in complete.iterrows()])
    fleiss = fleiss_kappa(counts) if len(complete) else float("nan")
    top = counts.max(axis=1) if len(complete) else np.array([], dtype=int)
    levels = pd.DataFrame([
        {"Kondisi": label, "Ulasan": int((top == n).sum()),
         "Persen (%)": (top == n).mean() * 100 if len(top) else np.nan}
        for n, label in [(3, "Ketiga kode sama"), (2, "Dua dari tiga kode sama"), (1, "Ketiga kode berbeda")]])

    def vote(row):
        vals = pd.Series([row[n] for n in names])
        top = vals.value_counts()
        return top.index[0] if top.iloc[0] >= 2 else UNRESOLVED

    complete["kode_akhir"] = complete.apply(vote, axis=1) if len(complete) else []
    return {"names": names, "merged": merged, "complete": complete, "filled": filled,
            "fleiss": fleiss, "levels": levels}


def apply_discussion(final: pd.DataFrame, codes: dict[int, str]) -> tuple[pd.DataFrame, bool]:
    """Isi kode akhir ulasan tanpa mayoritas dengan kode hasil diskusi.

    Hanya dipakai bila nomor ulasan tanpa mayoritas sama persis dengan nomor pada `codes`; selain itu data dikembalikan
    apa adanya. Nilai kedua menandai apakah kode diskusi dipakai.
    """
    out = final.copy()
    mask = out["kode_akhir"] == UNRESOLVED
    if not codes or not mask.any() or set(out.loc[mask, "no"]) != set(codes):
        return out, False
    out.loc[mask, "kode_akhir"] = out.loc[mask, "no"].map(codes)
    return out, True


def proportion_by_cluster(final: pd.DataFrame, key: pd.DataFrame) -> pd.DataFrame:
    df = final.merge(key, on="no", how="inner")
    df = df[df["kode_akhir"] != UNRESOLVED]
    if df.empty:
        return pd.DataFrame()
    t = pd.crosstab(df["cluster"], df["kode_akhir"]).reindex(columns=CODES, fill_value=0)
    pct = t.div(t.sum(axis=1), axis=0) * 100
    pct.insert(0, "Ulasan", t.sum(axis=1))
    pct.index.name = "Cluster"
    return pct.reset_index()


def dominant(prop: pd.DataFrame) -> dict[int, str]:
    """Konstruk dengan proporsi terbesar per cluster; bila seri, kodenya digabung dengan garis miring."""
    out = {}
    for _, row in prop.iterrows():
        vals = row[CODES].astype(float)
        out[int(row["Cluster"])] = "/".join(c for c in CODES if np.isclose(vals[c], vals.max()))
    return out


def construct_label(codes: str) -> str:
    """'LAY' -> 'Kualitas interaksi layanan (LAY)'; 'LAY/TEK' -> gabungan keduanya."""
    names = {c[0]: c[1] for c in TAM_CODES}

    def one(c: str) -> str:
        name = names.get(c, c)
        return name if name.endswith(f"({c})") else f"{name} ({c})"

    return "; ".join(one(c) for c in codes.split("/"))
