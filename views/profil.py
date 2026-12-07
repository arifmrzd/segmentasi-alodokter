import pandas as pd
import streamlit as st

from core import clustering as C
from core import pipeline, tam, ui
from core.thesis import KONSTRUK_DOMINAN, REKOMENDASI

st.title("Profil cluster")

a = pipeline.current()
s = a.settings
if not ui.guard(a):
    st.stop()
X = a.features.X[a.features.kept]
labels = a.labels
kw = C.keywords(X, labels, a.features.terms, 10)
rt = C.rating_table(a.df["score"], labels).set_index("Cluster")
dist = C.centroid_distance(a.V, labels, s.metric, s.p)

options = list(rt.index)
pick = st.segmented_control("Cluster", options, default=options[0], key="profil_c",
                            format_func=lambda c: f"Cluster {c}") or options[0]
row = rt.loc[pick]

items = [("Anggota", ui.idn(row["Ulasan"], 0), ""),
         ("Porsi data", f"{ui.idn(row['Ulasan'] / len(labels) * 100, 1)}%", f"dari {ui.idn(len(labels), 0)} ulasan")]
if a.df["score"].notna().any():
    items += [("Rata-rata rating", ui.idn(row["Rata-rata"], 2), "skala 1 sampai 5"),
              ("Rating 1–2", f"{ui.idn(row['Rating 1-2 (%)'], 1)}%", "porsi ulasan berating rendah")]
ui.stats(items)


def konstruk(c: int) -> tuple[str, str]:
    """Konstruk TAM dominan dan sumbernya: Tabel 4.24 bila sudah diisi, lalu hasil unggahan halaman Pemetaan TAM."""
    if KONSTRUK_DOMINAN.get(c):
        return tam.construct_label(KONSTRUK_DOMINAN[c]), "Konstruk dominan dari kode akhir pada Tabel 4.24."
    uploaded = st.session_state.get("tam_dominan") or {}
    if c in uploaded:
        return (tam.construct_label(uploaded[c]),
                "Konstruk dominan dihitung dari lembar pengkode dan kunci peneliti yang diunggah di halaman Pemetaan TAM.")
    return ("Menunggu hasil pengodean",
            "Konstruk dominan tampil setelah tiga lembar pengkode dan kunci peneliti diunggah di halaman Pemetaan TAM.")


ui.header("Tabel 4.38", "Rekomendasi faktor kepuasan")
if a.same_as_thesis and pick in REKOMENDASI:
    tema, saran = REKOMENDASI[pick]
    nama, sumber = konstruk(pick)
    ui.definition([("Tema segmen", tema), ("Konstruk TAM dominan", nama), ("Rekomendasi", saran)])
    st.caption(sumber)
else:
    st.info("Rekomendasi disusun dari tema sepuluh cluster pada pengaturan skripsi (Euclidean + Ward, k = 10). "
            "Tekan Kembalikan ke pengaturan skripsi di sidebar untuk melihatnya.")

ui.header("Tabel 4.19", "Kata kunci")
ui.bars(kw[pick])
st.caption("Angka = rata-rata bobot TF-IDF kata di cluster ini; panjang batang dibanding kata teratas.")

if a.df["score"].notna().any():
    ui.header("Tabel 4.21", "Distribusi rating")
    counts = [int(row[f"Rating {r}"]) for r in range(1, 6)]
    total = sum(counts) or 1
    ui.stats([(f"Rating {r}", ui.idn(n, 0), f"{ui.idn(n / total * 100, 1)}%") for r, n in zip(range(1, 6), counts)])

bar = ui.header("Tabel 4.20", "Ulasan paling dekat dengan pusat cluster")
with bar.popover("Atur tampilan", icon=":material/tune:", type="tertiary"):
    n_rep = st.slider("Jumlah ulasan", 3, 15, 5, key="profil_n")
rep = (pd.DataFrame({"Jarak": dist, "Rating": a.df["score"].to_numpy(), "Ulasan (teks asli)": a.df["content"].to_numpy()})
       [labels == pick].sort_values("Jarak").head(n_rep).reset_index(drop=True))
ui.table(rep, "t420", f"ulasan_representatif_cluster_{pick}", formats={"Jarak": lambda v: ui.idn(v)}, wrap=True,
         actions=bar)
ui.note(a.same_as_thesis, "Rating hanya konteks, bukan label sentimen.")

if a.same_as_thesis:
    with st.expander("Rekomendasi semua cluster"):
        rek = pd.DataFrame([{"Cluster": c, "Tema": REKOMENDASI[c][0], "Konstruk TAM dominan": konstruk(c)[0],
                             "Rekomendasi": REKOMENDASI[c][1]} for c in sorted(REKOMENDASI)])
        ui.table(rek, "profil_rek", "rekomendasi_per_cluster", wrap=True,
                 column_config={"Rekomendasi": st.column_config.TextColumn(width="large")})

with st.expander("Semua cluster dalam satu tabel"):
    full = rt.reset_index()
    full.insert(2, "Kata kunci", [", ".join(w for w, _ in kw[c]) for c in full["Cluster"]])
    fmt = {f"Rating {r}": (lambda v: ui.idn(v, 0)) for r in range(1, 6)}
    fmt.update({"Rata-rata": lambda v: ui.idn(v, 2), "Rating 5 (%)": lambda v: ui.idn(v, 1),
                "Rating 1-2 (%)": lambda v: ui.idn(v, 1)})
    ui.table(full, "profil_all", "profil_semua_cluster", formats=fmt,
             column_config={"Kata kunci": st.column_config.TextColumn(width="large")})
