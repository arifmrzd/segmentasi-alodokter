import numpy as np
import pandas as pd
import streamlit as st

from core import data, pipeline, ui, viz

st.title("Data dan fitur")

a = pipeline.current()
s = a.settings
raw, pre, clean = data.load_raw(), data.load_preprocessing(), data.load_clean()

if a.is_thesis_data:
    ui.header("Tabel 4.10", "Alur penyaringan data")
    ui.stats([
        ("Korpus mentah", ui.idn(len(raw), 0), "hasil scraping Google Play"),
        ("Penyaringan awal", ui.idn(len(pre), 0),
         f"{ui.idn(len(raw) - len(pre), 0)} dibuang. Syarat: tidak kosong, tidak duplikat, bukan bahasa Inggris"),
        ("Data akhir", ui.idn(len(clean), 0),
         f"{ui.idn(len(pre) - len(clean), 0)} dibuang. Syarat: ≥ 3 token, bukan pujian generik atau pertanyaan "
         "medis, teks unik"),
    ])

    bar = ui.header("Tabel 4.11", "Distribusi rating")

    def dist(scores):
        c = scores.value_counts().reindex(range(1, 6), fill_value=0)
        return c.to_numpy(), c.to_numpy() / c.sum() * 100

    n_clean, p_clean = dist(clean["score"])
    _, p_raw = dist(raw["score"])
    t411 = pd.DataFrame({"Rating": range(1, 6), "Jumlah ulasan": n_clean, "Persentase (%)": p_clean,
                         "Persentase korpus mentah (%)": p_raw})
    ui.table(t411, "t411", "tabel_4_11_distribusi_rating",
             formats={"Jumlah ulasan": lambda v: ui.idn(v, 0), "Persentase (%)": lambda v: ui.idn(v, 2),
                      "Persentase korpus mentah (%)": lambda v: ui.idn(v, 2)}, actions=bar)
    st.caption(f"Rata-rata rating turun dari {ui.idn(raw['score'].mean(), 2)} menjadi "
               f"{ui.idn(clean['score'].mean(), 2)} karena banyak ulasan pendek berating 5 terbuang.")

bar = ui.header("Gambar 4.1", "Term dengan bobot TF-IDF tertinggi")
X = a.features.X[a.features.kept]
dfc = X.getnnz(axis=0)
mean_w = np.asarray(X.mean(axis=0)).ravel()
terms = (pd.DataFrame({"Term": a.features.terms, "Rata-rata bobot": mean_w, "df": dfc, "df (%)": dfc / X.shape[0] * 100})
         .sort_values("Rata-rata bobot", ascending=False, kind="stable").reset_index(drop=True))
with bar.popover("Atur tampilan", icon=":material/tune:", type="tertiary"):
    n_terms = st.slider("Jumlah term", 10, 40, 20, key="g41_n")
    order = st.radio("Urutan", ["bobot", "abjad"], key="g41_order", horizontal=True, format_func=str.capitalize)
    show_vals = st.toggle("Tampilkan nilai", True, key="g41_vals")
    opts = ui.fig_options("g41", "Dua Puluh Term dengan Rata-rata Bobot TF-IDF Tertinggi", 480)
top = terms.head(n_terms)
ui.show_figure(viz.top_terms(top, opts.title, opts.height, order, show_vals), opts, "g41", top, actions=bar)
sparsity = (1 - X.nnz / (X.shape[0] * X.shape[1])) * 100
ui.note(a.is_thesis_data and s.min_df == 3,
        f"{ui.idn(X.shape[1], 0)} fitur (min_df = {s.min_df}), rata-rata {ui.idn(X.getnnz(axis=1).mean(), 2)} fitur "
        f"per ulasan, sparsity {ui.idn(sparsity, 2)}%."
        + (f" {s.space} menjelaskan {ui.idn(a.variance, 1)}% varians." if a.variance else ""))
