"""Token desain aplikasi: satu sumber untuk warna, tipografi, jarak, radius, dan template Plotly.

Keluarga warna diambil dari arsiran Tabel 3.1 skripsi (Waktu Penelitian). Rincian dan alasan tiap
token ada di docs/token_desain.md.
"""
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

TEAL = {
    "50": "#DAEEF3",
    "100": "#B6DDE8",
    "200": "#92CDDC",   # warna utama skripsi; latar dan isian saja (1,75:1 di atas putih)
    "500": "#31849B",   # grafik dan teks besar (4,28:1)
    "700": "#215868",   # teks aksen, tombol, tautan (7,89:1)
    "800": "#143740",
    "900": "#0F282F",   # teks utama (15,39:1)
}

COLOR = {
    "surface": "#FFFFFF",
    "surface_alt": "#EDF7F9",   # turunan: TEAL 50 dicampur putih 50%
    "border": TEAL["100"],
    "grid": "#E3F1F5",          # turunan: TEAL 50 dicampur putih 35%
    "text": TEAL["900"],
    "text_muted": "#41595F",    # 7,45:1 di atas putih
    "accent": TEAL["700"],
    "highlight": TEAL["200"],
    "neutral_line": "#7A8B91",  # garis dendrogram di atas titik potong (3,54:1)
    "invalid": TEAL["900"],
    "warning_text": "#8A4B08",  # 6,79:1 di atas putih, 5,66:1 di atas sidebar
}

# Cluster 1..10, sama persis dengan WARNA_CLUSTER di clustering.ipynb (Gambar 4.3). Teal skripsi untuk cluster
# terbesar, dipasangkan dengan terakota dan cokelat; semua >= 4:1 di atas putih, dan cluster yang bersebelahan di
# dendrogram berjarak dE >= 17 juga pada simulasi buta warna deutan dan protan.
CLUSTER = ["#31849B", "#C4613F", "#5C4033", "#7D2E4F", "#B5475B",
           "#1F5F6E", "#B5651D", "#2E4A7D", "#8A5A3C", "#5A6FB0"]

# Gambar 4.2: lima konfigurasi skripsi, dibedakan warna dan bentuk penanda.
CONFIG_STYLE = {
    ("euclidean", "ward"): (TEAL["700"], "circle"),
    ("euclidean", "complete"): ("#CC6677", "square"),
    ("euclidean", "average"): ("#9A7B12", "diamond"),
    ("cosine", "complete"): ("#3F88C5", "triangle-up"),
    ("cosine", "average"): ("#882255", "triangle-down"),
}

FONT = {
    "body": '"Source Sans", "Source Sans 3", "Source Sans Pro", sans-serif',
    "heading": '"Source Serif", "Source Serif 4", "Source Serif Pro", Georgia, serif',
}
TYPE_SCALE = {"caption": 13, "label": 14, "chart": 13, "body": 16, "h3": 20, "h2": 24, "h1": 32, "stat": 32}
SPACE = {"xs": 4, "sm": 8, "md": 12, "lg": 16, "xl": 24, "2xl": 32, "3xl": 48}
RADIUS = {"sm": 4, "md": 8}
CHART_HEIGHT = 380


def cluster_color(i: int) -> str:
    return CLUSTER[(i - 1) % len(CLUSTER)]


def _template() -> go.layout.Template:
    axis = dict(gridcolor=COLOR["grid"], linecolor=TEAL["100"], zerolinecolor=TEAL["100"],
                tickfont=dict(size=TYPE_SCALE["chart"], color=COLOR["text_muted"]),
                title=dict(font=dict(size=TYPE_SCALE["chart"] + 1, color=COLOR["text"])), automargin=True)
    return go.layout.Template(layout=dict(
        font=dict(family=FONT["body"], size=TYPE_SCALE["chart"], color=COLOR["text"]),
        title=dict(font=dict(family=FONT["heading"], size=17, color=COLOR["text"]), x=0, xanchor="left",
                   y=0.98, yanchor="top"),
        paper_bgcolor=COLOR["surface"], plot_bgcolor=COLOR["surface"], separators=",.",
        colorway=CLUSTER, xaxis=axis, yaxis=axis,
        hoverlabel=dict(bgcolor=COLOR["surface"], bordercolor=TEAL["500"],
                        font=dict(family=FONT["body"], size=TYPE_SCALE["chart"], color=COLOR["text"])),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0, title_text="",
                    font=dict(size=TYPE_SCALE["chart"])),
        margin=dict(l=8, r=16, t=64, b=8),
    ))


pio.templates["skripsi"] = _template()
TEMPLATE = "skripsi"

_CSS = f"""
<style>
.block-container {{padding-top: {SPACE['2xl']}px; padding-bottom: {SPACE['3xl']}px; max-width: 1100px;}}
h1, h2, h3, h4 {{color: {COLOR['text']}; letter-spacing: -0.01em;}}
.lead {{font-size: 1.05rem; line-height: 1.6; color: {COLOR['text']}; max-width: 68ch; margin: 0 0 {SPACE['lg']}px;}}
.stMarkdown p, .stMarkdown li {{line-height: 1.6;}}

[class*="st-key-sec_"] {{margin-top: {SPACE['xl']}px; padding-top: {SPACE['md']}px;
  border-top: 1px solid {TEAL['100']};}}
[data-testid="stMarkdownContainer"]:has(> .sec-head, > .toolbar-text) {{margin-bottom: 0;}}
.sec-head {{display: flex; flex-wrap: wrap; align-items: baseline; gap: {SPACE['xs']}px {SPACE['md']}px;}}
.sec-head h3 {{margin: 0; padding: 0; font-size: {TYPE_SCALE['h3']}px; line-height: 1.3;}}
.sec-ref {{color: {TEAL['700']}; font-size: {TYPE_SCALE['caption']}px; font-weight: 600;
  font-variant-numeric: tabular-nums; white-space: nowrap;}}
.toolbar-text {{margin: 0; color: {COLOR['text_muted']}; font-size: {TYPE_SCALE['caption']}px;
  font-variant-numeric: tabular-nums;}}

.kw {{display: grid; grid-auto-flow: column; grid-template-columns: repeat(2, minmax(0, 1fr));
  column-gap: {SPACE['2xl']}px; margin: {SPACE['sm']}px 0 0; padding: 0; list-style: none;}}
.kw li {{display: grid; grid-template-columns: minmax(7rem, 10rem) minmax(0, 1fr) 3.5rem; align-items: center;
  gap: {SPACE['md']}px; margin: 0; padding: {SPACE['sm']}px 0; border-bottom: 1px solid {COLOR['grid']};}}
.kw-term {{font-weight: 600; overflow-wrap: anywhere;}}
.kw-bar {{height: 10px; background: {COLOR['surface_alt']}; border-radius: 2px; overflow: hidden;}}
.kw-bar span {{display: block; height: 100%; background: {TEAL['200']};}}
.kw-val {{text-align: right; color: {COLOR['text_muted']}; font-size: {TYPE_SCALE['caption']}px;
  font-variant-numeric: tabular-nums;}}

.stats {{--n: 4; display: flex; flex-wrap: wrap; gap: 1px;
  margin: {SPACE['sm']}px 0; padding: 0; background: {TEAL['100']}; border: 1px solid {TEAL['100']};
  border-radius: {RADIUS['md']}px; overflow: hidden;}}
.stats-1 {{--n: 1;}} .stats-2 {{--n: 2;}} .stats-3 {{--n: 3;}} .stats-5 {{--n: 5;}}
.stat {{container-type: inline-size; flex: 1 1 calc((100% - var(--n) * 1px) / var(--n)); min-width: 0; margin: 0;
  background: {COLOR['surface']}; padding: {SPACE['md']}px {SPACE['lg']}px;}}
.stat dt {{margin: 0; color: {COLOR['text_muted']}; font-size: {TYPE_SCALE['label']}px; font-weight: 600;
  line-height: 1.3;}}
.stat dd {{margin: 0;}}
.stat .stat-value {{margin-top: {SPACE['sm']}px; color: {COLOR['text']}; font-size: min({TYPE_SCALE['stat']}px, 17cqi);
  font-weight: 600; line-height: 1.1; letter-spacing: -0.01em; font-variant-numeric: tabular-nums;
  overflow-wrap: anywhere;}}
.stat .stat-note {{margin-top: {SPACE['sm']}px; color: {COLOR['text_muted']}; font-size: {TYPE_SCALE['caption']}px;
  line-height: 1.45;}}
.rec {{margin: {SPACE['sm']}px 0 0; padding: 0;}}
.rec-row {{display: grid; grid-template-columns: minmax(8rem, 11rem) minmax(0, 1fr); align-items: baseline;
  gap: {SPACE['md']}px; padding: {SPACE['sm']}px 0; border-bottom: 1px solid {COLOR['grid']};}}
.rec dt {{margin: 0; color: {COLOR['text_muted']}; font-size: {TYPE_SCALE['label']}px; font-weight: 600;
  line-height: 1.3;}}
.rec dd {{margin: 0; color: {COLOR['text']}; line-height: 1.6;}}
@media (max-width: 800px) {{
  .rec-row {{grid-template-columns: minmax(0, 1fr); gap: {SPACE['xs']}px;}}
  .block-container {{padding-top: {SPACE['xl']}px;}}
  h1 {{font-size: {TYPE_SCALE['h1'] - 4}px !important;}}
  .stats {{--n: 2;}}
  .kw {{grid-auto-flow: row; grid-template-columns: minmax(0, 1fr); grid-template-rows: none !important;}}
  .stat .stat-value {{font-size: min({TYPE_SCALE['stat'] - 4}px, 17cqi);}}
}}
@media (max-width: 420px) {{
  h1 {{font-size: {TYPE_SCALE['h2']}px !important;}}
  .sec-head h3 {{font-size: {TYPE_SCALE['h3'] - 2}px;}}
  .stat {{padding: {SPACE['sm']}px {SPACE['md']}px;}}
  .stat .stat-value {{font-size: min({TYPE_SCALE['stat'] - 8}px, 17cqi);}}
  .kw li {{grid-template-columns: minmax(5rem, 8rem) minmax(0, 1fr) 3rem; gap: {SPACE['sm']}px;}}
}}

[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{
  color: {COLOR['text_muted']} !important; font-size: {TYPE_SCALE['caption']}px !important; opacity: 1 !important;
  line-height: 1.55;}}
[data-testid="stWidgetLabel"] p {{font-size: {TYPE_SCALE['label']}px !important;}}
[data-testid="stSidebarNavLink"] span {{font-size: {TYPE_SCALE['label']}px !important;}}
[data-testid="stTable"] th, [data-testid="stTable"] td {{font-size: {TYPE_SCALE['label']}px; line-height: 1.5;}}
[data-testid="stTable"] thead th {{background-color: {COLOR['surface_alt']}; color: {TEAL['800']};}}
[data-testid="stExpander"] summary p {{font-size: {TYPE_SCALE['label']}px;}}
.status-ok {{color: {TEAL['700']}; font-weight: 600;}}
.status-diff {{color: {COLOR['warning_text']}; font-weight: 600;}}
@media (prefers-reduced-motion: reduce) {{* {{transition: none !important; animation: none !important;}}}}
</style>
"""


def inject_css() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)
