"""Dashboard skripsi: Segmentasi Ulasan Pengguna Alodokter dengan Agglomerative Hierarchical Clustering.

Jalankan dengan: streamlit run app.py
"""
import streamlit as st

from core import sidebar, theme

st.set_page_config(page_title="Segmentasi Ulasan Alodokter", layout="wide", initial_sidebar_state="auto")
theme.inject_css()
sidebar.init_state()

nav = st.navigation([
    st.Page("views/ringkasan.py", title="Ringkasan", default=True),
    st.Page("views/data.py", title="Data dan fitur", url_path="data"),
    st.Page("views/evaluasi.py", title="Evaluasi", url_path="evaluasi"),
    st.Page("views/dendrogram.py", title="Dendrogram", url_path="dendrogram"),
    st.Page("views/profil.py", title="Profil cluster", url_path="profil"),
    st.Page("views/tam.py", title="Pemetaan TAM", url_path="tam"),
    st.Page("views/hasil.py", title="Hasil ulasan", url_path="hasil"),
    st.Page("views/tentang.py", title="Tentang", url_path="tentang"),
])
sidebar.render()
nav.run()
