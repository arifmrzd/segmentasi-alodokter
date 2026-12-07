import pandas as pd
import streamlit as st

from core import tam, ui
from core.thesis import TAM_CODES

st.title("Pemetaan TAM")
st.markdown('<p class="lead">Tema tiap cluster dikode ke konstruk TAM oleh tiga pengkode. Kesepakatan diukur '
            "dengan Fleiss' kappa.</p>", unsafe_allow_html=True)

bar = ui.header("Tabel 2.1", "Skema konstruk")
t21 = pd.DataFrame([c[:5] for c in TAM_CODES], columns=["Kode", "Konstruk", "Jenis", "Definisi", "Contoh tema"])
ui.table(t21, "t21", "tabel_2_1_skema_konstruk", wrap=True, actions=bar)

ui.header(None, "Hitung kesepakatan pengkode")
c1, c2 = st.columns(2)
files = c1.file_uploader("Tiga lembar pengkode (XLSX)", type=["xlsx"], accept_multiple_files=True, key="tam_files",
                         help="Format Pengkode_1.xlsx: kolom No, Ulasan, Kode, Catatan.")
key_file = c2.file_uploader("Kunci peneliti (XLSX, opsional)", type=["xlsx"], key="tam_key",
                            help="Kunci_Peneliti.xlsx, untuk proporsi konstruk per cluster.")

if not files:
    st.info("Hasil pengodean belum ada di Bab IV. Unggah tiga lembar Pengkode_n.xlsx yang sudah terisi.")
    st.stop()
if len(files) != 3:
    st.warning(f"Terunggah {len(files)} berkas; unggah tepat tiga lembar pengkode.")
    st.stop()

coders, errors = {}, []
for f in files:
    try:
        coders[f.name.rsplit(".", 1)[0]] = tam.read_coder_sheet(f.getvalue())
    except Exception as e:  # noqa: BLE001
        errors.append(f"{f.name}: {e}")
if errors:
    st.error("Lembar tidak bisa dibaca. " + "; ".join(errors) + ".")
    st.stop()

res = tam.agreement(coders)
if len(res["complete"]) == 0:
    st.info("Kolom Kode pada lembar masih kosong. Isi ketiga lembar lalu unggah ulang.")
    st.stop()

unresolved = int((res["complete"]["kode_akhir"] == tam.UNRESOLVED).sum())
ui.stats([
    ("Fleiss' kappa", ui.idn(res["fleiss"]), "tiga pengkode"),
    ("Tingkat (Landis & Koch)", tam.landis_koch(res["fleiss"]), ""),
    ("Perlu didiskusikan", f"{unresolved} ulasan", "ketiga kode berbeda"),
])
st.caption(f"Dari {len(res['complete'])} ulasan yang dikode lengkap. Kode akhir = suara terbanyak (2 dari 3).")

bar = ui.header(None, "Kesepakatan per ulasan")
ui.table(res["levels"], "tam_levels", "kesepakatan_per_ulasan",
         formats={"Persen (%)": lambda v: ui.idn(v, 1)}, actions=bar)

if key_file is not None:
    try:
        key = tam.read_key_sheet(key_file.getvalue())
    except Exception as e:  # noqa: BLE001
        st.error(f"Lembar kunci tidak bisa dibaca ({e}). Pastikan ada kolom no dan cluster.")
        st.stop()
    prop = tam.proportion_by_cluster(res["complete"], key)
    if not prop.empty:
        dom = tam.dominant(prop)
        prop["Dominan"] = prop["Cluster"].map(dom)
        st.session_state["tam_dominan"] = dom
        bar = ui.header("Tabel 4.24", "Proporsi konstruk per cluster (%)")
        ui.table(prop, "tam_prop", "proporsi_konstruk_per_cluster",
                 formats={c: (lambda v: ui.idn(v, 1)) for c in tam.CODES}, actions=bar)
        st.caption("Konstruk dominan dipakai pada rekomendasi faktor kepuasan di halaman Profil cluster.")
