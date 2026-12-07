"""Tabel "Skripsi vs Aplikasi": angka Bab IV dibandingkan dengan hasil hitung ulang pada pengaturan skripsi."""
import numpy as np
import pandas as pd

from core import clustering as C
from core import data, pipeline
from core.thesis import INVALID, K_MIN_SELECTION, REF, SILHOUETTE, TAM_CODES  # noqa: F401
from core.viz import idn


def build() -> pd.DataFrame:
    rows = []

    def add(part, item, thesis, app, d=None):
        if d is None:
            t, a = str(thesis), str(app)
        else:
            t, a = idn(thesis, d), idn(app, d)
        rows.append({"Bagian": part, "Butir": item, "Skripsi": t, "Aplikasi": a, "Status": "Sama" if t == a else "Beda"})

    raw, pre, clean = data.load_raw(), data.load_preprocessing(), data.load_clean()
    add("Tabel 4.10", "Korpus mentah", REF["n_mentah"], len(raw), 0)
    add("Tabel 4.10", "Setelah penyaringan awal", REF["n_awal"], len(pre), 0)
    add("Tabel 4.10", "Data akhir", REF["n_akhir"], len(clean), 0)
    add("Bab IV", "Teks unik pada korpus mentah", REF["n_unik"], raw["content"].str.strip().str.lower().nunique(), 0)
    for r in range(5):
        add("Tabel 4.3", f"Rating {r + 1} (mentah)", REF["rating_mentah"][r], int((raw["score"] == r + 1).sum()), 0)
        add("Tabel 4.11", f"Rating {r + 1} (bersih)", REF["rating_bersih"][r], int((clean["score"] == r + 1).sum()), 0)
    add("Tabel 4.3", "Rata-rata rating mentah", REF["rata_mentah"], raw["score"].mean(), 2)
    add("Tabel 4.11", "Rata-rata rating bersih", REF["rata_bersih"], clean["score"].mean(), 2)

    a = pipeline.thesis_run()
    X = a.features.X
    add("Tabel 4.12", "Kosakata sebelum min_df", REF["vocab_sebelum"], a.features.vocab_before, 0)
    add("Tabel 4.12", "Jumlah fitur", REF["n_fitur"], X.shape[1], 0)
    add("Tabel 4.12", "Rata-rata fitur per ulasan", REF["fitur_per_ulasan"], X.getnnz(axis=1).mean(), 2)
    add("Tabel 4.12", "Sparsity (%)", REF["sparsity"], (1 - X.nnz / np.prod(X.shape)) * 100, 2)
    mean_w = np.asarray(X.mean(axis=0)).ravel()
    order = np.argsort(-mean_w, kind="stable")[:20]
    for i, (term, w, _) in enumerate(REF["top20"]):
        add("Tabel 4.13", f"Term ke-{i + 1}", f"{term} ({idn(w, 4)})", f"{a.features.terms[order[i]]} ({idn(mean_w[order[i]], 4)})")
    for n, v in REF["svd_varians"].items():
        _, var = C.reduce(X, f"SVD {n}")
        add("Tabel 4.14", f"Varians SVD {n} (%)", v, var, 1)

    texts = pipeline.texts_of(clean)
    grid = pipeline.thesis_grid("skripsi", 3, "SVD 100", 2.0, 90.0, texts)
    for r in grid.itertuples():
        cfg = (r.metrik, r.metode)
        t = idn(SILHOUETTE[(cfg, r.k)]) + ("*" if (cfg, r.k) in INVALID else "")
        app = idn(r.silhouette) + ("" if r.valid else "*")
        rows.append({"Bagian": "Tabel 4.15", "Butir": f"{r.konfigurasi}, k = {r.k}", "Skripsi": t, "Aplikasi": app,
                     "Status": "Sama" if t == app else "Beda"})
    add("Tabel 4.15", "Pembagian valid", REF["n_valid"], int(grid["valid"].sum()), 0)
    elig = grid[grid["valid"] & (grid["k"] >= K_MIN_SELECTION)]
    add("Tabel 4.17", "Memenuhi aturan seleksi", REF["n_seleksi"], len(elig), 0)
    for space, ref in REF["sensitivitas"].items():
        g = pipeline.thesis_grid("skripsi", 3, space, 2.0, 90.0, texts)
        ok = g[g["valid"] & (g["k"] >= K_MIN_SELECTION)]
        add("Tabel 4.16", f"{space}: tertinggi mentah", ref["mentah"], g["silhouette"].max(), 3)
        add("Tabel 4.16", f"{space}: tertinggi valid k ≥ 4", ref["valid_k4"], ok["silhouette"].max(), 3)
        add("Tabel 4.16", f"{space}: kombinasi valid", ref["n_valid"], int(g["valid"].sum()), 0)

    top = elig.sort_values("silhouette", ascending=False, kind="stable").head(5).reset_index(drop=True)
    for i, (cfg, k, sil, mn, mx) in enumerate(REF["top5"]):
        r = top.iloc[i]
        add("Tabel 4.17", f"Peringkat {i + 1}", f"{C.config_label(*cfg)}, k = {k}, {idn(sil)}, {idn(mn, 2)}%–{idn(mx, 2)}%",
            f"{r['konfigurasi']}, k = {r['k']}, {idn(r['silhouette'])}, {idn(r['terkecil_pct'], 2)}%–{idn(r['terbesar_pct'], 2)}%")
    add("Bab IV", "Silhouette model terpilih", REF["sil_terpilih"], a.silhouette, 3)

    gaps = C.gap_table(a.Z, range(2, 11)).set_index("k")
    for k, (lo, hi, gap) in REF["celah"].items():
        add("Tabel 4.18", f"k = {k}: bawah / atas / celah", f"{idn(lo)} / {idn(hi)} / {idn(gap)}",
            f"{idn(gaps.loc[k, 'bawah'])} / {idn(gaps.loc[k, 'atas'])} / {idn(gaps.loc[k, 'celah'])}")

    ari = pipeline.stability("skripsi", 3, "SVD 100", "euclidean", 3.0, "ward", 10, texts)
    add("Bab IV", "ARI rata-rata", REF["ari"]["rata"], ari.mean(), 3)
    add("Bab IV", "ARI simpangan baku", REF["ari"]["sd"], ari.std(), 3)
    add("Bab IV", "ARI minimum / maksimum", f"{idn(REF['ari']['min'])} / {idn(REF['ari']['maks'])}",
        f"{idn(ari.min())} / {idn(ari.max())}")

    kw = C.keywords(X, a.labels, a.features.terms, 10)
    rt = C.rating_table(a.df["score"], a.labels).set_index("Cluster")
    for c, (n, pct, words, ratings, mean) in REF["cluster"].items():
        add("Tabel 4.19", f"Cluster {c}: anggota (persen)", f"{n} ({idn(pct, 1)}%)",
            f"{int(rt.loc[c, 'Ulasan'])} ({idn(rt.loc[c, 'Ulasan'] / len(a.labels) * 100, 1)}%)")
        add("Tabel 4.19", f"Cluster {c}: 10 kata kunci", ", ".join(words), ", ".join(w for w, _ in kw[c]))
        add("Tabel 4.21", f"Cluster {c}: rating 1–5", " / ".join(map(str, ratings)),
            " / ".join(str(int(rt.loc[c, f"Rating {r}"])) for r in range(1, 6)))
        add("Tabel 4.21", f"Cluster {c}: rata-rata rating", mean, rt.loc[c, "Rata-rata"], 2)
    return pd.DataFrame(rows)
