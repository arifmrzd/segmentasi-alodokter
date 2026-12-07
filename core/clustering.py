"""Ekstraksi fitur, AHC, dan evaluasi. Fungsi di sini tidak bergantung pada Streamlit agar bisa diuji."""
from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import linkage
from scipy.spatial.distance import pdist
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import adjusted_rand_score, pairwise_distances, silhouette_score
from sklearn.preprocessing import normalize

SPACES = {"SVD 100": 100, "SVD 50": 50, "SVD 20": 20, "TF-IDF murni": None}

METRICS = {
    "euclidean": "Euclidean",
    "cosine": "Cosine",
    "cityblock": "Manhattan (cityblock)",
    "minkowski": "Minkowski",
    "chebyshev": "Chebyshev",
    "correlation": "Correlation",
}
METHODS = {
    "ward": "Ward",
    "complete": "Complete",
    "average": "Average",
    "single": "Single",
    "weighted": "Weighted (WPGMA)",
    "centroid": "Centroid",
    "median": "Median",
}
EUCLIDEAN_ONLY = {"ward", "centroid", "median"}
THESIS_CONFIGS = [("euclidean", "ward"), ("euclidean", "complete"), ("euclidean", "average"),
                  ("cosine", "complete"), ("cosine", "average")]


def config_label(metric: str, method: str) -> str:
    return f"{METRICS[metric]} + {METHODS[method]}"


def is_valid_combo(metric: str, method: str) -> bool:
    return metric == "euclidean" or method not in EUCLIDEAN_ONLY


def allowed_methods(metric: str, explore: bool) -> list[str]:
    if not explore:
        return [m for mt, m in THESIS_CONFIGS if mt == metric]
    return [m for m in METHODS if is_valid_combo(metric, m)]


@dataclass
class Features:
    X: object            # matriks TF-IDF jarang (csr)
    terms: np.ndarray
    df: np.ndarray       # document frequency tiap term
    vocab_before: int
    kept: np.ndarray     # indeks baris yang punya minimal satu fitur


def tfidf(texts: list[str], min_df: int) -> Features:
    vec = TfidfVectorizer(tokenizer=str.split, token_pattern=None, lowercase=False, min_df=min_df, norm="l2",
                          dtype=np.float64)
    X = vec.fit_transform(texts)
    allv = TfidfVectorizer(tokenizer=str.split, token_pattern=None, lowercase=False).fit(texts)
    kept = np.flatnonzero(X.getnnz(axis=1) > 0)
    return Features(X=X.tocsr(), terms=vec.get_feature_names_out(), df=X.getnnz(axis=0),
                    vocab_before=len(allv.vocabulary_), kept=kept)


def reduce(X, space: str, seed: int = 42) -> tuple[np.ndarray, float | None]:
    """Vektor masukan AHC dan varians yang dijelaskan (None untuk TF-IDF murni)."""
    n = SPACES[space]
    if n is None:
        return X.toarray(), None
    n = min(n, X.shape[1] - 1)
    svd = TruncatedSVD(n_components=n, random_state=seed)
    V = normalize(svd.fit_transform(X))
    return V, float(svd.explained_variance_ratio_.sum() * 100)


def distance_matrix(V: np.ndarray, metric: str, p: float = 3.0) -> np.ndarray:
    kw = {"p": p} if metric == "minkowski" else {}
    D = pairwise_distances(V, metric=metric, **kw)
    D = np.nan_to_num((D + D.T) / 2, nan=0.0)
    np.clip(D, 0, None, out=D)
    np.fill_diagonal(D, 0)
    return D


def build_linkage(V: np.ndarray, metric: str, method: str, p: float = 3.0) -> np.ndarray:
    # pdist, bukan matriks D: urutan penggabungan pada jarak kembar jadi sama dengan AgglomerativeClustering.
    # Dengan matriks D, Euclidean + Complete pada TF-IDF murni memberi 7 kombinasi valid, bukan 11.
    kw = {"p": p} if metric == "minkowski" else {}
    y = np.nan_to_num(pdist(V, metric=metric, **kw), nan=0.0)
    return linkage(y, method=method)


def cut_k(Z: np.ndarray, k: int) -> np.ndarray:
    """Label 0..k-1 dari n-k penggabungan pertama.

    Dipakai sebagai ganti fcluster(maxclust) karena tetap menghasilkan tepat k cluster pada linkage
    centroid dan median yang tingginya bisa tidak monoton.
    """
    n = Z.shape[0] + 1
    parent = np.arange(2 * n - 1)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for i in range(n - k):
        a, b = int(Z[i, 0]), int(Z[i, 1])
        parent[find(a)] = n + i
        parent[find(b)] = n + i
    roots = np.array([find(i) for i in range(n)])
    _, labels = np.unique(roots, return_inverse=True)
    return labels


def k_for_height(Z: np.ndarray, h: float) -> int:
    n = Z.shape[0] + 1
    return int(n - np.count_nonzero(Z[:, 2] <= h))


def order_by_size(labels: np.ndarray) -> np.ndarray:
    """Cluster 1 = anggota terbanyak, mengikuti urutan pada Tabel 4.19."""
    order = pd.Series(labels).value_counts().index
    mapping = {old: new for new, old in enumerate(order, 1)}
    return pd.Series(labels).map(mapping).to_numpy()


def cut_threshold(Z: np.ndarray, k: int) -> float:
    return float((Z[-k, 2] + Z[-(k - 1), 2]) / 2)


def silhouette(D: np.ndarray, labels: np.ndarray) -> float:
    if len(np.unique(labels)) < 2:
        return float("nan")
    return float(silhouette_score(D, labels, metric="precomputed"))


def scale_label(s: float) -> str:
    """Skala Kaufman & Rousseeuw (1990) sebagaimana ditulis di Bab III."""
    if s is None or np.isnan(s):
        return "-"
    s = round(s, 2)
    if s >= 0.71:
        return "Struktur kuat"
    if s >= 0.51:
        return "Struktur wajar"
    if s >= 0.26:
        return "Struktur lemah"
    return "Tidak berstruktur"


def size_check(labels: np.ndarray, min_pct: float, max_pct: float) -> dict:
    sizes = np.bincount(labels)
    sizes = sizes[sizes > 0]
    n = len(labels)
    mn, mx = sizes.min() / n * 100, sizes.max() / n * 100
    return {"min_n": int(sizes.min()), "min_pct": float(mn), "max_pct": float(mx),
            "valid": bool(mn >= min_pct and mx <= max_pct)}


def evaluate(D_by_metric: dict, Z_by_cfg: dict, ks, min_pct: float, max_pct: float, space: str = "") -> pd.DataFrame:
    rows = []
    for (metric, method), Z in Z_by_cfg.items():
        for k in ks:
            lab = cut_k(Z, k)
            chk = size_check(lab, min_pct, max_pct)
            sil = silhouette(D_by_metric[metric], lab)
            rows.append({"ruang": space, "metrik": metric, "metode": method,
                         "konfigurasi": config_label(metric, method), "k": k, "silhouette": sil,
                         "kategori": scale_label(sil), "terkecil_n": chk["min_n"],
                         "terkecil_pct": chk["min_pct"], "terbesar_pct": chk["max_pct"], "valid": chk["valid"]})
    return pd.DataFrame(rows)


def gap_table(Z: np.ndarray, ks) -> pd.DataFrame:
    return pd.DataFrame([{"k": k, "bawah": float(Z[-k, 2]), "atas": float(Z[-(k - 1), 2]),
                          "celah": float(Z[-(k - 1), 2] - Z[-k, 2])} for k in ks])


def stability(V: np.ndarray, metric: str, method: str, k: int, labels: np.ndarray, reps: int, frac: float,
              seed: int, p: float = 3.0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = V.shape[0]
    out = []
    for _ in range(reps):
        idx = np.sort(rng.choice(n, int(frac * n), replace=False))
        sub = cut_k(build_linkage(V[idx], metric, method, p), k)
        out.append(adjusted_rand_score(labels[idx], sub))
    return np.array(out)


def keywords(X, labels: np.ndarray, terms: np.ndarray, n: int) -> dict:
    out = {}
    for c in np.unique(labels):
        mu = np.asarray(X[labels == c].mean(axis=0)).ravel()
        idx = np.argsort(-mu, kind="stable")[:n]
        out[int(c)] = [(terms[i], float(mu[i])) for i in idx]
    return out


def centroid_distance(V: np.ndarray, labels: np.ndarray, metric: str, p: float = 3.0) -> np.ndarray:
    ks = np.unique(labels)
    centers = np.vstack([V[labels == c].mean(axis=0) for c in ks])
    kw = {"p": p} if metric == "minkowski" else {}
    dist = pairwise_distances(V, centers, metric=metric, **kw)
    pos = np.searchsorted(ks, labels)
    return dist[np.arange(len(V)), pos]


def rating_table(scores: pd.Series, labels: np.ndarray) -> pd.DataFrame:
    s = pd.to_numeric(scores, errors="coerce")
    t = (pd.crosstab(labels, s).reindex(columns=range(1, 6), fill_value=0))
    t.columns = [f"Rating {r}" for r in t.columns]
    t.insert(0, "Ulasan", pd.Series(labels).value_counts().sort_index().to_numpy())
    t["Rata-rata"] = pd.Series(s.to_numpy()).groupby(labels).mean().to_numpy()
    tot = t[[f"Rating {r}" for r in range(1, 6)]].sum(axis=1).replace(0, np.nan)
    t["Rating 5 (%)"] = t["Rating 5"] / tot * 100
    t["Rating 1-2 (%)"] = (t["Rating 1"] + t["Rating 2"]) / tot * 100
    t.index.name = "Cluster"
    return t.reset_index()
