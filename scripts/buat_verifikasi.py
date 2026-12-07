"""Menulis docs/verifikasi.md dari core.verify.build(). Jalankan: python scripts/buat_verifikasi.py"""
import logging
import sys
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
warnings.filterwarnings("ignore")
logging.getLogger("streamlit").setLevel(logging.ERROR)

import sklearn  # noqa: E402
import scipy  # noqa: E402

from core import verify  # noqa: E402

t = verify.build()
n_diff = int((t["Status"] == "Beda").sum())
lines = [
    "# Verifikasi: Skripsi vs Aplikasi",
    "",
    "Kolom Skripsi disalin dari Bab IV. Kolom Aplikasi dihitung ulang dari `data/ulasan_bersih.csv` dengan pengaturan "
    f"skripsi (scikit-learn {sklearn.__version__}, scipy {scipy.__version__}). Dibuat oleh `scripts/buat_verifikasi.py`.",
    "",
    f"**{len(t) - n_diff} dari {len(t)} butir sama; {n_diff} berbeda.**",
    "",
    "| Bagian | Butir | Skripsi | Aplikasi | Status |",
    "|---|---|---|---|---|",
]
lines += [f"| {r.Bagian} | {r.Butir} | {r.Skripsi} | {r.Aplikasi} | {r.Status} |" for r in t.itertuples()]
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs" / "verifikasi.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"{len(t) - n_diff}/{len(t)} sama, {n_diff} beda")
print(t[t["Status"] == "Beda"].to_string(index=False))
