import streamlit as st

from core import clustering as C
from core import data, ui
from core.thesis import DEFAULTS

st.title("Tentang")
st.markdown('<p class="lead">Dashboard ini menyajikan hasil skripsi tentang segmentasi ulasan pengguna Alodokter, '
            "dari data ulasan sampai rekomendasi faktor kepuasan layanan kesehatan digital.</p>",
            unsafe_allow_html=True)

ui.header(None, "Penelitian")
ui.definition([
    ("Judul", "Segmentasi Ulasan Pengguna Alodokter Menggunakan Hierarchical Clustering untuk Analisis Faktor "
              "Kepuasan Layanan Kesehatan Digital"),
    ("Peneliti", "Arif Maulana Rizadi"),
])

ui.header(None, "Data dan metode")
ui.definition([
    ("Sumber data", "Ulasan publik aplikasi Alodokter di Google Play berbahasa Indonesia, periode 2024–2025"),
    ("Jumlah ulasan", f"{ui.idn(len(data.load_raw()), 0)} ulasan mentah; {ui.idn(len(data.load_clean()), 0)} "
                      "ulasan dianalisis setelah preprocessing"),
    ("Ekstraksi fitur", f"TF-IDF (min_df = {DEFAULTS['min_df']}) yang direduksi dengan TruncatedSVD 100 komponen"),
    ("Clustering", "Agglomerative Hierarchical Clustering dengan lima konfigurasi jarak dan linkage; pengaturan "
                   f"skripsi {C.config_label(DEFAULTS['metric'], DEFAULTS['method'])}, k = {DEFAULTS['k']}"),
    ("Evaluasi", "Silhouette Score dan stabilitas ARI"),
    ("Interpretasi", "Tema setiap cluster dipetakan ke konstruk Technology Acceptance Model (TAM)"),
])

ui.header(None, "Isi dashboard")
ui.definition([
    ("Ringkasan", "Angka utama, temuan utama, dan tabel seluruh cluster"),
    ("Data dan fitur", "Alur penyaringan data, distribusi rating, dan term dengan bobot TF-IDF tertinggi"),
    ("Evaluasi", "Silhouette Score lima konfigurasi pada k = 2 sampai 10"),
    ("Dendrogram", "Struktur penggabungan cluster beserta garis potong"),
    ("Profil cluster", "Kata kunci, rating, ulasan representatif, dan rekomendasi setiap cluster"),
    ("Pemetaan TAM", "Skema konstruk TAM dan kesepakatan tiga pengkode"),
    ("Hasil ulasan", "Seluruh ulasan beserta cluster-nya, dengan saringan dan unduhan"),
])
st.caption("Pengaturan di sidebar berlaku untuk semua halaman. Dengan pengaturan bawaan, angka yang tampil sama "
           "dengan Bab IV skripsi.")

ui.header(None, "Aplikasi")
ui.definition([
    ("Teknologi", "Python 3.12, Streamlit, scikit-learn, SciPy, pandas, dan Plotly"),
    ("Kode sumber", "github.com/arifmrzd/segmentasi-alodokter", "https://github.com/arifmrzd/segmentasi-alodokter"),
    ("Versi online", "segmentasi-alodokter.streamlit.app", "https://segmentasi-alodokter.streamlit.app"),
])
st.caption("Rating hanya menjadi konteks, bukan label sentimen, dan identitas pengguna Google Play tidak ditampilkan. "
           "Dashboard ini dibuat untuk keperluan akademik dan tidak berafiliasi dengan Alodokter.")
