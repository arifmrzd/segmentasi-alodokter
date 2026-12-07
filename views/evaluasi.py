import pandas as pd
import streamlit as st

from core import clustering as C
from core import pipeline, ui, viz
from core.theme import TEAL
from core.thesis import K_MIN_SELECTION

st.title("Evaluasi")

a = pipeline.current()
s = a.settings
texts = pipeline.texts_of(a.df)
same = a.is_thesis_data and s.space == "SVD 100" and s.min_df == 3 and (s.min_pct, s.max_pct) == (2.0, 90.0)

with st.spinner("Menghitung 45 pembagian cluster..."):
    grid = pipeline.thesis_grid(a.data_key, s.min_df, s.space, s.min_pct, s.max_pct, texts)
eligible = grid[grid["valid"] & (grid["k"] >= K_MIN_SELECTION)].sort_values("silhouette", ascending=False,
                                                                           kind="stable")
best = eligible.iloc[0] if len(eligible) else None

if best is not None:
    st.markdown(f'<p class="lead">Terpilih <b>{best["konfigurasi"]}, k = {best["k"]}</b> dengan Silhouette '
                f'{ui.idn(best["silhouette"])} ({C.scale_label(best["silhouette"]).lower()}). '
                f'{int(grid["valid"].sum())} dari {len(grid)} pembagian valid.</p>', unsafe_allow_html=True)
else:
    st.warning("Tidak ada pembagian yang memenuhi aturan seleksi pada pengaturan ini.")
st.caption(f"Aturan: pembagian tidak valid bila cluster terkecil < {ui.idn(s.min_pct, 0)}% atau terbesar > "
           f"{ui.idn(s.max_pct, 0)}% data; dari yang valid pada k ≥ {K_MIN_SELECTION}, dipilih Silhouette tertinggi.")

bar = ui.header("Gambar 4.2", "Silhouette Score per jumlah cluster")
labels = {C.config_label(*c): c for c in C.THESIS_CONFIGS}
with bar.popover("Atur tampilan", icon=":material/tune:", type="tertiary"):
    chosen = st.multiselect("Konfigurasi", list(labels), default=list(labels), key="g42_cfg")
    mark = st.toggle("Tandai tidak valid", True, key="g42_x")
    vals = st.toggle("Tampilkan nilai", False, key="g42_vals")
    opts = ui.fig_options("g42", f"Silhouette Score Lima Konfigurasi ({s.space})", 400)
if chosen:
    fig = viz.silhouette_lines(grid, opts.title, opts.height, [labels[c] for c in chosen], mark, vals, s.config, a.k)
    ui.show_figure(fig, opts, "g42", grid.drop(columns=["ruang"]), actions=bar)
else:
    st.info("Belum ada konfigurasi yang dipilih. Pilih minimal satu lewat tombol Atur tampilan di kanan judul.")

bar = ui.header("Tabel 4.15", "Nilai Silhouette")
pivot = grid.assign(sel=grid.apply(lambda r: f"{ui.idn(r['silhouette'])}{'' if r['valid'] else '*'}", axis=1))
pivot = pivot.pivot(index="k", columns="konfigurasi", values="sel")
pivot = pivot[[C.config_label(*c) for c in C.THESIS_CONFIGS]].reset_index()


def mark_best(styler):
    if best is None:
        return styler
    col, k = best["konfigurasi"], int(best["k"])
    return styler.apply(lambda row: [f"background-color: {TEAL['200']}; font-weight: 600"
                                     if (c == col and row["k"] == k) else "" for c in row.index], axis=1)


ui.table(pivot, "t415", f"tabel_4_15_silhouette_{s.space}", style_fn=mark_best, actions=bar,
         column_config={c: st.column_config.TextColumn(alignment="right") for c in pivot.columns if c != "k"})
ui.note(same, "Tanda * = tidak valid. Sel berwarna = pembagian terpilih.")

if s.explore:
    bar = ui.header(None, f"Semua kombinasi jarak dan linkage pada k = {a.k}")
    st.caption("Di luar skripsi. Butuh beberapa detik.")
    sig = (a.data_key, s.min_df, s.space, s.p, a.k, s.min_pct, s.max_pct)
    if bar.button("Hitung semua kombinasi"):
        st.session_state["explore_done"] = sig
    if st.session_state.get("explore_done") == sig:
        with st.spinner("Menghitung..."):
            ex = pipeline.explore_grid(*sig, texts)
        ex = ex.sort_values("silhouette", ascending=False, kind="stable").reset_index(drop=True)
        top_valid = ex[ex["valid"]].index.min() if ex["valid"].any() else None
        view = ex[["konfigurasi", "silhouette", "kategori", "terkecil_pct", "terbesar_pct", "valid"]].rename(columns={
            "konfigurasi": "Konfigurasi", "silhouette": "Silhouette", "kategori": "Kategori",
            "terkecil_pct": "Terkecil (%)", "terbesar_pct": "Terbesar (%)", "valid": "Valid"})
        view["Valid"] = view["Valid"].map({True: "Ya", False: "Tidak"})
        ui.table(view, "explore_tbl", f"semua_kombinasi_k{a.k}", highlight=pd.Series(view.index == top_valid),
                 actions=bar,
                 formats={"Silhouette": lambda v: ui.idn(v), "Terkecil (%)": lambda v: ui.idn(v, 2),
                          "Terbesar (%)": lambda v: ui.idn(v, 2)})
