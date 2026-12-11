"""Panel pengaturan di sidebar. Semua nilai disimpan di st.session_state dengan awalan set_."""
import streamlit as st

from core import clustering as C
from core import data, pipeline
from core.thesis import DEFAULTS

_KEYS = {f"set_{k}": v for k, v in DEFAULTS.items()}
_CFG_KEYS = ("cfg_skripsi", "cfg_eksplorasi")


def init_state() -> None:
    st.session_state.setdefault("set_source", "skripsi")
    st.session_state.setdefault("set_height", None)
    for k, v in _KEYS.items():
        st.session_state.setdefault(k, v)


def reset_to_thesis() -> None:
    for k, v in _KEYS.items():
        st.session_state[k] = v
    st.session_state["set_source"] = "skripsi"
    st.session_state["set_height"] = None


def _on_config(key: str) -> None:
    st.session_state["set_metric"], st.session_state["set_method"] = st.session_state[key]


def _on_explore() -> None:
    s = st.session_state
    if not s["set_explore"]:
        if (s["set_metric"], s["set_method"]) not in C.THESIS_CONFIGS:
            s["set_metric"], s["set_method"] = DEFAULTS["metric"], DEFAULTS["method"]
        s["set_min_pct"], s["set_max_pct"] = DEFAULTS["min_pct"], DEFAULTS["max_pct"]


def _configs(explore: bool) -> list[tuple[str, str]]:
    if not explore:
        return C.THESIS_CONFIGS
    rest = [(m, l) for m in C.METRICS for l in C.allowed_methods(m, True) if (m, l) not in C.THESIS_CONFIGS]
    return C.THESIS_CONFIGS + rest


def _upload() -> None:
    up = st.file_uploader("File CSV atau Excel berisi teks yang sudah dipraproses", type=["csv", "xlsx"],
                          help=f"Maksimal {data.MAX_UPLOAD_ROWS:,} baris.".replace(",", "."))
    if up is None:
        st.session_state.pop("upload_df", None)
        st.caption("Selama belum ada file, analisis tetap memakai data skripsi.")
        return
    try:
        raw = data.read_upload(up.name, up.getvalue())
    except Exception as e:  # noqa: BLE001
        st.error(f"File tidak bisa dibaca ({e}). Pastikan CSV atau XLSX dengan baris judul kolom.")
        st.session_state.pop("upload_df", None)
        return
    cols = list(raw.columns)
    none = "(tidak ada)"
    opt = [none] + cols
    g_text = data.guess_column(cols, ["ulasan_bersih", "teks_bersih", "clean_text"], ("bersih", "clean", "stem"))
    g_orig = data.guess_column(cols, ["content", "ulasan", "review"], ("asli", "raw"))
    g_score = data.guess_column(cols, ["score", "rating", "bintang"])
    c_text = st.selectbox("Kolom teks bersih", cols, index=cols.index(g_text) if g_text else 0)
    c_orig = st.selectbox("Kolom ulasan asli", opt, index=opt.index(g_orig) if g_orig else 0)
    c_score = st.selectbox("Kolom rating", opt, index=opt.index(g_score) if g_score else 0)
    df, notes = data.prepare_upload(raw, c_text, None if c_orig == none else c_orig,
                                    None if c_score == none else c_score, None)
    if len(df) < data.MIN_ROWS:
        st.error(f"Hanya {len(df)} ulasan berisi teks; butuh minimal {data.MIN_ROWS}.")
        st.session_state.pop("upload_df", None)
        return
    if data.same_as_thesis(df):
        # Isi teks identik dengan data skripsi: pakai data skripsi agar hasil dan cache-nya sama persis.
        st.session_state["upload_df"] = data.load_clean()
        st.session_state["upload_key"] = "skripsi"
        st.session_state["upload_notes"] = []
        st.caption("Isi teks sama persis dengan data skripsi, jadi dianggap data skripsi.")
        return
    st.session_state["upload_df"] = df
    st.session_state["upload_key"] = data.upload_key(up.getvalue()) + f"-{c_text}"
    st.session_state["upload_notes"] = notes


def _height_slider() -> None:
    a = pipeline.try_current()
    if a is None:
        st.caption("Tinggi potong belum bisa dihitung: data tidak menghasilkan fitur.")
        return
    Z = a.Z
    n = Z.shape[0] + 1
    # batas atas sedikit di bawah penggabungan terakhir agar minimal tersisa 2 cluster
    lo, hi = round(float(Z[-min(20, n - 1), 2]), 3), round(float(Z[-1, 2]) - 0.001, 3)
    h = st.session_state.get("set_height")
    if h is None or not lo <= h <= hi:
        k0 = min(st.session_state["set_k"], 20, n - 1)
        h = min(max(round(C.cut_threshold(Z, k0), 3), lo), hi)
    # Batas slider berubah mengikuti dendrogram (min_df, ruang fitur, konfigurasi). Widget dengan batas baru
    # dibuat ulang oleh Streamlit, jadi nilainya disimpan sendiri di set_height, bukan lewat key widget.
    h = st.slider("Tinggi potong dendrogram", lo, hi, value=h, step=0.001, format="%.3f",
                  key=f"height_slider_{lo}_{hi}")
    st.session_state["set_height"] = h
    st.caption(f"Menghasilkan k = {C.k_for_height(Z, h)} cluster.")


def render() -> None:
    init_state()
    s = st.session_state
    with st.sidebar:
        st.markdown("### Pengaturan")
        explore = s["set_explore"]
        options = _configs(explore)
        cur = (s["set_metric"], s["set_method"])
        if cur not in options:
            s["set_metric"], s["set_method"] = cur = (DEFAULTS["metric"], DEFAULTS["method"])
        key = _CFG_KEYS[int(explore)]
        # Nilai widget ditulis ulang lewat session state; menghapus key saja membuat browser tetap menampilkan dan
        # mengirim pilihan lama, sehingga tombol Kembalikan ke pengaturan skripsi tidak berbekas di sidebar.
        if s.get(key) != cur:
            s[key] = cur
        st.selectbox("Konfigurasi AHC", options, key=key,
                     format_func=lambda c: C.config_label(*c), on_change=_on_config, args=(key,),
                     help="Lima konfigurasi yang diuji di skripsi. Terpilih: Euclidean + Ward.")
        if s["set_cut_mode"] == "height":
            _height_slider()
        else:
            # Rentang tetap 2-20: mengubah batas slider membuat Streamlit membuat ulang widget dan nilainya hilang.
            st.slider("Jumlah cluster (k)", 2, 20, key="set_k", help="Skripsi memilih k = 10.")

        # Status diisi setelah panel Lanjutan diproses: berkas yang baru diunggah di Lanjutan langsung terhitung
        # sebagai perbedaan pada putaran yang sama, bukan baru pada interaksi berikutnya.
        status = st.container()

        # Tanpa key, expander dibuat ulang (tertutup) setiap kali elemen di atasnya muncul/hilang.
        # key + bind menyimpan status buka/tutup di session state dan URL, jadi tetap terbuka saat rerun dan refresh.
        with st.expander("Lanjutan", key="lanjutan", bind="query-params"):
            st.radio("Sumber data", ["skripsi", "unggah"], key="set_source", horizontal=True,
                     format_func={"skripsi": "Data skripsi", "unggah": "Unggah"}.get)
            if s["set_source"] == "unggah":
                _upload()
            st.selectbox("Ruang fitur", list(C.SPACES), key="set_space",
                         help="Skripsi: SVD 100. Lainnya adalah pembanding pada Tabel 4.16.")
            st.number_input("min_df", 1, 20, key="set_min_df", step=1, help="Skripsi: 3.")
            st.radio("Potong dendrogram", ["k", "height"], key="set_cut_mode", horizontal=True,
                     format_func={"k": "Jumlah cluster", "height": "Tinggi"}.get)
            st.toggle("Jarak dan linkage di luar skripsi", key="set_explore", on_change=_on_explore,
                      help="Menambah Manhattan, Minkowski, Chebyshev, Correlation serta Single, Weighted, "
                           "Centroid, Median. Ward, centroid, dan median hanya dengan Euclidean.")
            if s["set_metric"] == "minkowski":
                st.slider("p (Minkowski)", 1.0, 6.0, key="set_p", step=0.5)
            if explore:
                c1, c2 = st.columns(2)
                c1.number_input("Terkecil (%)", 0.0, 20.0, key="set_min_pct", step=0.5)
                c2.number_input("Terbesar (%)", 50.0, 100.0, key="set_max_pct", step=1.0)

        with status:
            diff = pipeline.settings_from_state().differences()
            if s["set_source"] == "unggah" and s.get("upload_df") is not None and s.get("upload_key") != "skripsi":
                diff = ["data"] + diff
            if diff:
                st.markdown(f'<span class="status-diff">Berbeda dari skripsi:</span> {", ".join(diff)}.',
                            unsafe_allow_html=True)
                st.button("Kembalikan ke pengaturan skripsi", on_click=reset_to_thesis, width="stretch")
            else:
                st.markdown('<span class="status-ok">Sama dengan pengaturan skripsi.</span>', unsafe_allow_html=True)
