"""Komponen tampilan bersama: judul blok bernomor, tabel dengan unduhan, dan grafik dengan pengaturan."""
import re
from dataclasses import dataclass
from html import escape
from io import BytesIO

import pandas as pd
import streamlit as st
from streamlit.delta_generator import DeltaGenerator

from core.theme import CHART_HEIGHT, TEAL
from core.viz import idn

__all__ = ["idn", "header", "toolbar", "stats", "bars", "note", "table", "FigOptions", "fig_options", "show_figure",
           "guard", "definition"]


def header(ref: str | None, title: str) -> DeltaGenerator:
    """Judul blok; ref = nomor tabel/gambar di skripsi. Mengembalikan wadah tombol aksi di kanan judul."""
    row = st.container(horizontal=True, vertical_alignment="center", gap="small", key=f"sec_{_slug(title)}")
    ref_html = f'<span class="sec-ref">{escape(ref)}</span>' if ref else ""
    row.markdown(f'<div class="sec-head"><h3>{escape(title)}</h3>{ref_html}</div>', unsafe_allow_html=True,
                 width="stretch")
    return row.container(horizontal=True, horizontal_alignment="right", width="content", gap="small")


def toolbar(text: str) -> DeltaGenerator:
    """Baris keterangan singkat dengan wadah tombol aksi di kanan, untuk tabel tanpa judul blok."""
    row = st.container(horizontal=True, vertical_alignment="center", gap="small")
    row.markdown(f'<p class="toolbar-text">{escape(text)}</p>', unsafe_allow_html=True, width="stretch")
    return row.container(horizontal=True, horizontal_alignment="right", width="content", gap="small")


def stats(items: list[tuple[str, str, str]]) -> None:
    """Deret angka ringkas. items: (label, nilai, keterangan); keterangan boleh kosong."""
    cells = "".join(
        f'<div class="stat"><dt>{escape(label)}</dt><dd class="stat-value">{escape(value)}</dd>'
        + (f'<dd class="stat-note">{escape(note)}</dd>' if note else "") + "</div>"
        for label, value, note in items)
    n = min(len(items), 5)
    st.markdown(f'<dl class="stats stats-{n}">{cells}</dl>', unsafe_allow_html=True)


def bars(items: list[tuple[str, float]], digits: int = 3) -> None:
    """Daftar berperingkat dengan batang sebanding nilai terbesar; dua kolom dibaca dari atas ke bawah."""
    top = max((v for _, v in items), default=0) or 1
    rows = "".join(
        f'<li><span class="kw-term">{escape(label)}</span>'
        f'<span class="kw-bar" aria-hidden="true"><span style="width:{v / top * 100:.1f}%"></span></span>'
        f'<span class="kw-val">{idn(v, digits)}</span></li>'
        for label, v in items)
    per_col = -(-len(items) // 2)
    st.markdown(f'<ol class="kw" style="grid-template-rows: repeat({per_col}, auto)">{rows}</ol>',
                unsafe_allow_html=True)


def definition(rows: list[tuple[str, ...]]) -> None:
    """Daftar label-isi bergaris pemisah antarbaris, seperti daftar kata kunci; misalnya rekomendasi satu cluster.

    Tiap baris (label, isi) atau (label, isi, url); dengan url, isi menjadi tautan.
    """
    def cell(row: tuple[str, ...]) -> str:
        text = escape(row[1])
        return f'<a href="{escape(row[2])}" target="_blank">{text}</a>' if len(row) > 2 else text

    body = "".join(f'<div class="rec-row"><dt>{escape(row[0])}</dt><dd>{cell(row)}</dd></div>' for row in rows)
    st.markdown(f'<dl class="rec">{body}</dl>', unsafe_allow_html=True)


def note(same: bool, text: str = "") -> None:
    """Keterangan singkat di bawah blok; menandai bila pengaturan aktif berbeda dari skripsi."""
    if not same:
        text = ("Pengaturan aktif berbeda dari skripsi. " + text).strip()
    if text:
        st.caption(text)


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")[:60] or "data"


def _xlsx(df: pd.DataFrame) -> bytes:
    buf = BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as xw:
        df.to_excel(xw, index=False, sheet_name="data")
    return buf.getvalue()


def _downloads(df: pd.DataFrame, key: str, filename: str, xlsx: bool = True,
               actions: DeltaGenerator | None = None) -> None:
    name = _slug(filename)
    with (actions if actions is not None else st).popover("Unduh", icon=":material/download:", type="tertiary"):
        st.download_button("CSV", df.to_csv(index=False).encode("utf-8-sig"), f"{name}.csv", "text/csv",
                           key=f"{key}_csv", width="stretch")
        if xlsx:
            st.download_button("XLSX", _xlsx(df), f"{name}.xlsx",
                               "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                               key=f"{key}_xlsx", width="stretch")


def table(df: pd.DataFrame, key: str, filename: str, formats: dict | None = None, highlight=None,
          height: int | str = "auto", column_config: dict | None = None, style_fn=None, wrap: bool = False,
          actions: DeltaGenerator | None = None) -> None:
    """Tabel dengan unduhan CSV/XLSX. Urutan dan lebar kolom diatur langsung di tabel.

    formats: {kolom: fungsi format}, untuk angka berkoma tanpa mengubah nilai asli.
    highlight: Series boolean sejajar baris, diberi latar TEAL 200.
    wrap: tabel statis yang membungkus teks panjang alih-alih memotongnya.
    actions: wadah dari header()/toolbar(); tanpa itu tombol Unduh ditaruh di bawah tabel.
    """
    styler = df.style.format({c: f for c, f in (formats or {}).items() if c in df.columns}, na_rep="-")
    if highlight is not None:
        mask = highlight.to_numpy()
        styler = styler.apply(lambda r: [f"background-color: {TEAL['200']}" if mask[df.index.get_loc(r.name)]
                                         else "" for _ in r], axis=1)
    if style_fn is not None:
        styler = style_fn(styler)
    styler = styler.hide(axis="index")
    if wrap:
        st.table(styler)
    else:
        st.dataframe(styler, hide_index=True, width="stretch", height=height, column_config=column_config)
    _downloads(df, key, filename, actions=actions)


@dataclass
class FigOptions:
    title: str
    name: str
    height: int
    fmt: str


def fig_options(key: str, title: str, height: int = CHART_HEIGHT) -> FigOptions:
    """Isi umum popover 'Atur tampilan'. title kosong = judul tidak digambar; judul blok sudah menamai grafik."""
    h = st.slider("Tinggi (piksel)", 300, 1000, height, step=20, key=f"{key}_h")
    show = st.toggle("Judul di dalam gambar", False, key=f"{key}_show_title",
                     help="Untuk gambar yang diunduh lewat ikon kamera di pojok kanan atas grafik.")
    t = st.text_input("Judul grafik", title, key=f"{key}_title", disabled=not show)
    fmt = st.radio("Format gambar", ["png", "svg"], key=f"{key}_fmt", horizontal=True, format_func=str.upper)
    return FigOptions(title=t if show else "", name=t or title, height=h, fmt=fmt)


def show_figure(fig, opts: FigOptions, key: str, data: pd.DataFrame | None = None,
                actions: DeltaGenerator | None = None) -> None:
    cfg = {"displaylogo": False, "modeBarButtonsToRemove": ["lasso2d", "select2d"],
           "toImageButtonOptions": {"format": opts.fmt, "filename": _slug(opts.name), "scale": 2}}
    st.plotly_chart(fig, theme=None, config=cfg, key=f"{key}_chart", width="stretch")
    if data is not None:
        _downloads(data, f"{key}_data", opts.name, xlsx=False, actions=actions)


def guard(a) -> bool:
    """Hentikan halaman yang butuh minimal dua cluster. Mengembalikan True bila aman."""
    if a.k < 2:
        st.warning("Tinggi potong ini menyisakan satu cluster. Turunkan tinggi potong di sidebar.")
        return False
    return True
