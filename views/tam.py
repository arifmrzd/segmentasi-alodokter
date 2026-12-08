import pandas as pd
import streamlit as st

from core import simpanan, tam, ui
from core.thesis import KODE_DISKUSI, TAM_CODES

st.title("Pemetaan TAM")
st.markdown('<p class="lead">Tema tiap cluster dikode ke konstruk TAM oleh tiga pengkode. Kesepakatan diukur '
            "dengan Fleiss' kappa.</p>", unsafe_allow_html=True)

bar = ui.header("Tabel 2.1", "Skema konstruk")
t21 = pd.DataFrame([c[:5] for c in TAM_CODES], columns=["Kode", "Konstruk", "Jenis", "Definisi", "Contoh tema"])
ui.table(t21, "t21", "tabel_2_1_skema_konstruk", wrap=True, actions=bar)

ui.header(None, "Hitung kesepakatan pengkode")
c1, c2 = st.columns(2)


def unggah(col, group: str, label: str, n: int, read, hint: str) -> dict[str, bytes]:
    """Kotak unggah, atau daftar berkas tersimpan dengan tombol Ganti file. Hanya berkas yang terbaca yang disimpan."""
    saved = simpanan.load(group)
    if saved:
        col.markdown(f"**{label}**\n\n" + "\n".join(f"- `{name}`" for name in saved))
        col.button("Ganti file", key=f"tam_ganti_{group}", icon=":material/refresh:", on_click=simpanan.clear,
                   args=(group,))
        return saved
    up = col.file_uploader(label, type=["xlsx"], accept_multiple_files=n > 1, key=f"tam_{group}", help=hint)
    up = up if isinstance(up, list) else [up] if up else []
    if not up:
        return {}
    files = {f.name: f.getvalue() for f in up}
    if len(up) != n or len(files) != n:
        col.warning(f"Terunggah {len(up)} berkas; unggah tepat tiga lembar pengkode dengan nama berbeda.")
        return {}
    errors = []
    for name, raw in files.items():
        try:
            read(raw)
        except Exception as e:  # noqa: BLE001
            errors.append(f"{name}: {e}")
    if errors:
        col.error("Lembar tidak bisa dibaca. " + "; ".join(errors) + ".")
        return {}
    simpanan.save(group, files)
    st.rerun()


sheets = unggah(c1, simpanan.PENGKODE, "Tiga lembar pengkode (XLSX)", 3, tam.read_coder_sheet,
                "Format Pengkode_1.xlsx: kolom No, Ulasan, Kode, Catatan.")
key_file = unggah(c2, simpanan.KUNCI, "Kunci peneliti (XLSX, opsional)", 1, tam.read_key_sheet,
                  "Kunci_Peneliti.xlsx, untuk proporsi konstruk per cluster.")
st.caption("Berkas tersimpan di komputer ini sampai diganti." if simpanan.is_local() else
           "Berkas tersimpan selama tab ini terbuka dan hilang bila halaman dimuat ulang.")

if not sheets:
    st.info("Hasil pengodean skripsi ada di Tabel 4.23 dan Tabel 4.24: Fleiss' kappa 0,748 (substansial) dari 300 "
            "ulasan. Untuk menghitungnya ulang, unggah tiga lembar Pengkode_n.xlsx yang sudah terisi; tambahkan kunci "
            "peneliti untuk melihat proporsi konstruk per cluster.")
    st.stop()

coders = {name.rsplit(".", 1)[0]: tam.read_coder_sheet(raw) for name, raw in sheets.items()}
res = tam.agreement(coders)
if len(res["complete"]) == 0:
    st.info("Kolom Kode pada lembar masih kosong. Isi ketiga lembar, lalu tekan Ganti file dan unggah ulang.")
    st.stop()

tingkat, _, asing = tam.landis_koch(res["fleiss"]).partition(" (")
unresolved = int((res["complete"]["kode_akhir"] == tam.UNRESOLVED).sum())
ui.stats([
    ("Fleiss' kappa", ui.idn(res["fleiss"]), "tiga pengkode"),
    ("Tingkat (Landis & Koch)", tingkat, asing.rstrip(")")),
    ("Perlu didiskusikan", f"{unresolved} ulasan", "ketiga kode berbeda"),
])
st.caption(f"Dari {len(res['complete'])} ulasan yang dikode lengkap. Kode akhir = suara terbanyak (2 dari 3).")

bar = ui.header(None, "Kesepakatan per ulasan")
ui.table(res["levels"], "tam_levels", "kesepakatan_per_ulasan",
         formats={"Persen (%)": lambda v: ui.idn(v, 1)}, actions=bar)

if key_file:
    key = tam.read_key_sheet(next(iter(key_file.values())))
    final, discussed = tam.apply_discussion(res["complete"], KODE_DISKUSI)
    prop = tam.proportion_by_cluster(final, key)
    if not prop.empty:
        prop["Dominan"] = prop["Cluster"].map(tam.dominant(prop))
        bar = ui.header("Tabel 4.24", "Proporsi konstruk per cluster (%)")
        ui.table(prop, "tam_prop", "proporsi_konstruk_per_cluster",
                 formats={c: (lambda v: ui.idn(v, 1)) for c in tam.CODES}, actions=bar)
        note = (f"Ulasan nomor {', '.join(map(str, sorted(KODE_DISKUSI)))} memakai kode hasil diskusi pengkode. "
                if discussed else
                f"{unresolved} ulasan tanpa kode mayoritas tidak diikutkan. " if unresolved else "")
        st.caption(note + "Dihitung dari berkas yang diunggah. Rekomendasi di halaman Profil cluster tetap memakai "
                   "konstruk dominan Tabel 4.24 di skripsi.")
