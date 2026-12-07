"""Menjalankan semua pasangan jarak x linkage (termasuk yang tidak sah) pada setiap ruang fitur.

Pasangan sah harus menghasilkan tepat k cluster dan Silhouette berhingga; pasangan tidak sah harus ditolak
oleh is_valid_combo sebelum sampai ke scipy. Jalankan: python scripts/uji_kombinasi.py
"""
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from core import clustering as C  # noqa: E402

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "ulasan_bersih.csv", keep_default_na=False)
F = C.tfidf(df["ulasan_bersih"].tolist(), 3)

rows, t0 = [], time.time()
for space in C.SPACES:
    V, _ = C.reduce(F.X, space)
    for metric in C.METRICS:
        for p in ([1.0, 2.0, 3.0, 4.5] if metric == "minkowski" else [None]):
            D = C.distance_matrix(V, metric, p or 3.0)
            assert np.isfinite(D).all(), f"jarak tidak berhingga: {space} {metric}"
            for method in C.METHODS:
                name = f"{space} | {metric}{'' if p is None else f' p={p}'} + {method}"
                if not C.is_valid_combo(metric, method):
                    assert method not in C.allowed_methods(metric, True)
                    rows.append((name, "ditolak (hanya Euclidean)", "-"))
                    continue
                Z = C.build_linkage(V, metric, method, p or 3.0)
                worst = []
                for k in range(2, 21):
                    lab = C.cut_k(Z, k)
                    assert len(np.unique(lab)) == k, f"{name}: k={k} menghasilkan {len(np.unique(lab))} cluster"
                    s = C.silhouette(D, lab)
                    assert np.isfinite(s), f"{name}: Silhouette tidak berhingga pada k={k}"
                    worst.append(s)
                h = C.cut_threshold(Z, 5)
                assert C.k_for_height(Z, h) >= 1
                rows.append((name, "ok", f"{min(worst):.3f} .. {max(worst):.3f}"))

out = pd.DataFrame(rows, columns=["kombinasi", "status", "rentang Silhouette k=2..20"])
print(out.to_string(index=False))
ok = (out["status"] == "ok").sum()
print(f"\n{ok} kombinasi sah berjalan tanpa galat, {len(out) - ok} kombinasi tidak sah ditolak, "
      f"{time.time() - t0:.0f} detik.")
