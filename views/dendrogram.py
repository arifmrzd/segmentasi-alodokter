import pandas as pd
import streamlit as st

from core import clustering as C
from core import pipeline, ui, viz
from core.thesis import DENDRO_P, K_RANGE

st.title("Dendrogram")

a = pipeline.current()
s = a.settings
if not ui.guard(a):
    st.stop()

bar = ui.header("Gambar 4.3", f"Dendrogram {C.config_label(s.metric, s.method)}")
with bar.popover("Atur tampilan", icon=":material/tune:", type="tertiary"):
    orient = st.radio("Orientasi", ["vertikal", "horizontal"], key="g43_orient", horizontal=True,
                      format_func=str.capitalize)
    p = st.slider("Jumlah simpul", 10, 80, DENDRO_P, step=5, key="g43_p", help="Skripsi: 30 simpul terakhir.")
    font = st.slider("Ukuran huruf", 9, 18, 12, key="g43_font")
    cut = st.toggle("Garis potong", True, key="g43_cut")
    colored = st.toggle("Warna per cluster", True, key="g43_color")
    leaf = st.selectbox("Label daun", ["ukuran", "cluster", "tanpa"], key="g43_leaf",
                        format_func={"ukuran": "Ukuran simpul", "cluster": "Nomor cluster", "tanpa": "Tanpa"}.get)
    opts = ui.fig_options("g43", f"Dendrogram {s.metric.capitalize()} dengan {s.method.capitalize()}", 460)
fig = viz.dendrogram(a.Z, a.labels, a.threshold, a.k, opts.title, opts.height, p, orient, cut, colored, leaf, font,
                     f"Jarak ({s.method}, {s.metric})")
ui.show_figure(fig, opts, "g43")
ui.note(a.same_as_thesis, f"Garis putus-putus memotong menjadi {a.k} cluster pada tinggi {ui.idn(a.threshold)}. "
        "Dibaca dari bawah: makin rendah titik gabung, makin mirip.")

with st.expander("Tabel 4.18 · Celah tinggi per jumlah cluster"):
    gaps = C.gap_table(a.Z, K_RANGE).rename(columns={"bawah": "Tinggi bawah", "atas": "Tinggi atas", "celah": "Celah"})
    ui.table(gaps, "t418", "tabel_4_18_celah_dendrogram", highlight=gaps["k"] == a.k,
             formats={c: (lambda v: ui.idn(v)) for c in ["Tinggi bawah", "Tinggi atas", "Celah"]})
    big = gaps.loc[gaps["Celah"].idxmax()]
    st.caption(f"Celah terbesar pada k = {int(big['k'])}. Memotong pada celah terbesar hanya heuristik; skripsi "
               "memilih k ≥ 4 agar cluster bisa dipetakan ke konstruk TAM.")
