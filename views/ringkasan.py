import pandas as pd
import streamlit as st

from core import clustering as C
from core import data, pipeline, ui

st.title("Segmentasi Ulasan Pengguna Alodokter")
st.markdown('<p class="lead">Ulasan Google Play 2024–2025 dikelompokkan dengan Agglomerative Hierarchical '
            "Clustering untuk membaca faktor kepuasan layanan kesehatan digital.</p>", unsafe_allow_html=True)

with st.spinner("Menghitung clustering..."):
    a = pipeline.current()
s = a.settings
for n in a.notes:
    st.info(n)
if not ui.guard(a):
    st.stop()

ari = pipeline.stability(a.data_key, s.min_df, s.space, s.metric, s.p, s.method, a.k, pipeline.texts_of(a.df))
ui.stats([
    ("Ulasan dianalisis", ui.idn(len(a.df), 0),
     f"dari {ui.idn(len(data.load_raw()), 0)} ulasan mentah" if a.is_thesis_data else ""),
    ("Jumlah cluster", str(a.k), C.config_label(s.metric, s.method)),
    ("Silhouette Score", ui.idn(a.silhouette), C.scale_label(a.silhouette)),
    ("Stabilitas (ARI)", ui.idn(float(ari.mean())),
     ("Stabil sebagian" if ari.mean() < 0.8 else "Stabil") + " (15 subsampel 80%)"),
])

if a.same_as_thesis:
    ui.header(None, "Temuan utama")
    st.markdown(
        "- Seluruh skor Silhouette masuk kategori *tidak berstruktur*, jadi 10 cluster dipakai sebagai segmentasi "
        "tematik untuk ditafsirkan, bukan bukti kelompok alami yang terpisah jelas.\n"
        "- Empat cluster berpusat pada masalah: gagal masuk dan OTP (10), konsultasi berbayar yang tidak dibalas (3), "
        "obat dan resep (6), serta keluhan beragam (2).\n"
        "- Enam cluster berisi apresiasi yang berbagi kata seperti ramah, cepat, dan penjelasan, sehingga terpisah "
        "hanya oleh kata yang paling dominan.")

bar = ui.header("Tabel 4.19 dan 4.21", "Cluster yang terbentuk")
X = a.features.X[a.features.kept]
kw = C.keywords(X, a.labels, a.features.terms, 5)
rt = C.rating_table(a.df["score"], a.labels)
summary = pd.DataFrame({
    "Cluster": rt["Cluster"], "Anggota": rt["Ulasan"], "Persen": rt["Ulasan"] / len(a.labels) * 100,
    "Kata kunci utama": [", ".join(w for w, _ in kw[c]) for c in rt["Cluster"]],
    "Rata-rata rating": rt["Rata-rata"], "Rating 1–2 (%)": rt["Rating 1-2 (%)"],
})
ui.table(summary, "ringkas", "ringkasan_cluster",
         formats={"Persen": lambda v: ui.idn(v, 1), "Rata-rata rating": lambda v: ui.idn(v, 2),
                  "Rating 1–2 (%)": lambda v: ui.idn(v, 1)},
         column_config={"Kata kunci utama": st.column_config.TextColumn(width="large")}, actions=bar)
ui.note(a.same_as_thesis, "Cluster 1 adalah yang terbesar. Rating hanya konteks, bukan label sentimen.")
st.page_link("views/profil.py", label="Lihat profil tiap cluster")
