import pandas as pd
import streamlit as st

from core import clustering as C
from core import pipeline, ui

st.title("Hasil ulasan")

a = pipeline.current()
s = a.settings
if not ui.guard(a):
    st.stop()

df = pd.DataFrame({
    "Cluster": a.labels,
    "Rating": a.df["score"].to_numpy(),
    "Ulasan (teks asli)": a.df["content"].to_numpy(),
    "Ulasan bersih": a.df["ulasan_bersih"].to_numpy(),
    "Jarak ke centroid": C.centroid_distance(a.V, a.labels, s.metric, s.p),
})

c1, c2, c3 = st.columns([2, 2, 3])
clusters = c1.multiselect("Cluster", sorted(df["Cluster"].unique()), key="hasil_c",
                          format_func=lambda c: f"Cluster {c}", placeholder="Semua")
ratings = c2.multiselect("Rating", [1, 2, 3, 4, 5], key="hasil_r", placeholder="Semua")
q = c3.text_input("Cari kata", key="hasil_q", placeholder="misalnya: refund")

view = df
if clusters:
    view = view[view["Cluster"].isin(clusters)]
if ratings:
    view = view[view["Rating"].isin(ratings)]
if q:
    view = view[view["Ulasan (teks asli)"].str.contains(q, case=False, regex=False)]
view = view.reset_index(drop=True)

bar = ui.toolbar(f"{ui.idn(len(view), 0)} dari {ui.idn(len(df), 0)} ulasan")
if view.empty:
    st.info("Tidak ada ulasan yang cocok. Kosongkan salah satu saringan atau ganti kata.")
else:
    ui.table(view, "hasil_tbl", f"hasil_ulasan_k{a.k}", height=560, formats={"Jarak ke centroid": lambda v: ui.idn(v)},
             column_config={"Ulasan (teks asli)": st.column_config.TextColumn(width="large")}, actions=bar)
