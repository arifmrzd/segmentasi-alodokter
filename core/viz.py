"""Tiga grafik yang ada di Bab IV: Gambar 4.1, 4.2, dan 4.3."""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
from scipy.cluster.hierarchy import dendrogram as scipy_dendrogram

from core import clustering as C
from core.theme import COLOR, CONFIG_STYLE, TEAL, TEMPLATE, cluster_color


def idn(x: float, d: int = 3) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "-"
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def _base(fig: go.Figure, title: str, height: int, legend: str = "bawah") -> go.Figure:
    # Streamlit tetap mengisi plot_bgcolor dan font meski theme=None, jadi nilai template ditulis eksplisit.
    t = pio.templates[TEMPLATE].layout
    # Legenda mendatar membungkus sendiri ke baris baru di layar sempit; legenda di kanan memakan lebar plot di HP.
    leg = {"bawah": dict(orientation="h", yanchor="top", y=-0.24, xanchor="left", x=0),
           "atas": dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
           "kanan": dict(orientation="v", yanchor="top", y=1, xanchor="left", x=1.01)}[legend]
    fig.update_layout(template=TEMPLATE, title_text=title or None, height=height, plot_bgcolor=t.plot_bgcolor,
                      paper_bgcolor=t.paper_bgcolor, font=t.font, title_font=t.title.font, separators=t.separators,
                      hoverlabel=t.hoverlabel, legend=leg, margin=dict(l=8, r=16, t=56 if title else 24, b=8))
    axis = dict(gridcolor=t.xaxis.gridcolor, linecolor=t.xaxis.linecolor, zerolinecolor=t.xaxis.zerolinecolor,
                title_font=t.xaxis.title.font.to_plotly_json())
    fig.update_xaxes(**axis)
    fig.update_yaxes(**axis)
    tick = t.xaxis.tickfont.to_plotly_json()
    for ax in (fig.layout.xaxis, fig.layout.yaxis):
        if ax.tickfont.size is None:
            ax.tickfont = tick
    fig.update_layout(legend_font=t.legend.font.to_plotly_json())
    return fig


def top_terms(terms: pd.DataFrame, title: str, height: int, order: str, show_values: bool) -> go.Figure:
    """Gambar 4.1. terms: kolom Term dan Rata-rata bobot."""
    d = terms.sort_values("Term" if order == "abjad" else "Rata-rata bobot",
                          ascending=order != "abjad")
    fig = go.Figure(go.Bar(
        x=d["Rata-rata bobot"], y=d["Term"], orientation="h",
        marker=dict(color=TEAL["200"], line=dict(color=TEAL["500"], width=1)),
        text=[idn(v, 4) for v in d["Rata-rata bobot"]] if show_values else None,
        textposition="outside", cliponaxis=False,
        customdata=d[["df", "df (%)"]].to_numpy(),
        hovertemplate="<b>%{y}</b><br>Rata-rata bobot %{x:.4f}<br>df %{customdata[0]} ulasan "
                      "(%{customdata[1]:.1f}%)<extra></extra>"))
    fig.update_layout(xaxis_title="Rata-rata bobot TF-IDF", yaxis_title=None, bargap=0.25)
    return _base(fig, title, height)


def silhouette_lines(grid: pd.DataFrame, title: str, height: int, configs: list, mark_invalid: bool,
                     show_values: bool, active: tuple | None, active_k: int | None) -> go.Figure:
    """Gambar 4.2. Garis per konfigurasi; tanda X untuk hasil tidak valid."""
    fig = go.Figure()
    for cfg in configs:
        g = grid[(grid["metrik"] == cfg[0]) & (grid["metode"] == cfg[1])].sort_values("k")
        color, symbol = CONFIG_STYLE.get(cfg, (COLOR["text_muted"], "circle"))
        fig.add_trace(go.Scatter(
            x=g["k"], y=g["silhouette"], name=C.config_label(*cfg), mode="lines+markers" + ("+text" if show_values else ""),
            line=dict(color=color, width=2), marker=dict(symbol=symbol, size=8, color=color),
            text=[idn(v) for v in g["silhouette"]] if show_values else None, textposition="top center",
            textfont=dict(size=13, color=color),
            customdata=np.stack([g["terkecil_pct"], g["terbesar_pct"],
                                 np.where(g["valid"], "valid", "tidak valid")], axis=1),
            hovertemplate="<b>" + C.config_label(*cfg) + "</b>, k = %{x}<br>Silhouette %{y:.3f}"
                          "<br>Terkecil %{customdata[0]:.2f}% · terbesar %{customdata[1]:.2f}%"
                          "<br>%{customdata[2]}<extra></extra>"))
    if mark_invalid:
        bad = grid[~grid["valid"] & grid.apply(lambda r: (r["metrik"], r["metode"]) in configs, axis=1)]
        fig.add_trace(go.Scatter(x=bad["k"], y=bad["silhouette"], mode="markers", name="Tidak valid (< 2% atau > 90%)",
                                 marker=dict(symbol="x-thin", size=13, line=dict(width=2.2, color=COLOR["invalid"])),
                                 hoverinfo="skip"))
    if active and active_k and active in configs:
        row = grid[(grid["metrik"] == active[0]) & (grid["metode"] == active[1]) & (grid["k"] == active_k)]
        if len(row):
            fig.add_trace(go.Scatter(x=row["k"], y=row["silhouette"], mode="markers", name="Pengaturan aktif",
                                     marker=dict(size=20, color="rgba(0,0,0,0)",
                                                 line=dict(width=3, color=TEAL["200"])), hoverinfo="skip"))
    fig.update_layout(xaxis=dict(title="Jumlah cluster (k)", dtick=1), yaxis=dict(title="Silhouette Score"),
                      hovermode="closest")
    return _base(fig, title, height)


def _representative_leaf(Z: np.ndarray) -> np.ndarray:
    n = Z.shape[0] + 1
    rep = np.arange(2 * n - 1)
    for i in range(n - 1):
        rep[n + i] = rep[int(Z[i, 0])]
    return rep


def dendrogram(Z: np.ndarray, labels: np.ndarray, threshold: float, k: int, title: str, height: int, p: int,
               orientation: str, show_cut: bool, color_clusters: bool, leaf_label: str, font_size: int,
               y_title: str) -> go.Figure:
    """Gambar 4.3. labels: cluster 1..k per ulasan (urutan baris sama dengan matriks)."""
    n = Z.shape[0] + 1
    rep = _representative_leaf(Z)

    def color_of(c: int) -> str:
        return cluster_color(c) if color_clusters else COLOR["neutral_line"]

    def link_color(node: int) -> str:
        if node >= n and Z[node - n, 2] < threshold:
            return color_of(int(labels[rep[node]]))
        return COLOR["neutral_line"]

    R = scipy_dendrogram(Z, truncate_mode="lastp", p=min(p, n), no_plot=True, link_color_func=link_color)
    vertical = orientation == "vertikal"
    fig = go.Figure()
    by_color: dict[str, tuple[list, list]] = {}
    for ic, dc, col in zip(R["icoord"], R["dcoord"], R["color_list"]):
        xs, ys = by_color.setdefault(col, ([], []))
        xs += list(ic) + [None]
        ys += list(dc) + [None]
    for col, (xs, ys) in by_color.items():
        fig.add_trace(go.Scatter(x=xs if vertical else ys, y=ys if vertical else xs, mode="lines",
                                 line=dict(color=col, width=1.6), hoverinfo="skip", showlegend=False))

    leaf_pos = 5 + 10 * np.arange(len(R["leaves"]))
    sizes, clusters = [], []
    for node in R["leaves"]:
        if node < n:
            sizes.append(1)
        else:
            sizes.append(int(Z[node - n, 3]))
        clusters.append(int(labels[rep[node]]))
    if leaf_label == "ukuran":
        ticktext = [f"({s})" for s in sizes]
    elif leaf_label == "cluster":
        ticktext = [f"C{c}" for c in clusters]
    else:
        ticktext = [""] * len(sizes)
    # Cluster yang hanya satu simpul terpangkas tidak punya cabang sendiri; batangnya diwarnai sampai garis potong.
    if color_clusters:
        whole = [node < n or Z[node - n, 2] < threshold for node in R["leaves"]]
        for x, c, ok in zip(leaf_pos, clusters, whole):
            if ok and clusters.count(c) == 1:
                stem, span = [x, x], [0, threshold]
                fig.add_trace(go.Scatter(x=stem if vertical else span, y=span if vertical else stem, mode="lines",
                                         line=dict(color=cluster_color(c), width=1.6), hoverinfo="skip",
                                         showlegend=False))
    hover = [f"Cluster {c}<br>{s:,} ulasan pada simpul ini".replace(",", ".") for c, s in zip(clusters, sizes)]
    fig.add_trace(go.Scatter(
        x=leaf_pos if vertical else np.zeros(len(leaf_pos)), y=np.zeros(len(leaf_pos)) if vertical else leaf_pos,
        mode="markers", marker=dict(size=9, color=[color_of(c) for c in clusters], line=dict(width=1, color="#FFFFFF")),
        text=hover, hovertemplate="%{text}<extra></extra>", showlegend=False))

    leaf_axis = dict(tickmode="array", tickvals=leaf_pos, ticktext=ticktext, showgrid=False,
                     tickfont=dict(size=font_size), title=dict(text="Ukuran cluster pada simpul terpangkas"
                                                                if leaf_label == "ukuran" else None))
    dist_axis = dict(title=y_title, rangemode="tozero", tickfont=dict(size=font_size))
    if vertical:
        fig.update_layout(xaxis=dict(**leaf_axis, tickangle=-90), yaxis=dist_axis)
    else:
        fig.update_layout(yaxis=dict(**leaf_axis, autorange="reversed"), xaxis=dist_axis)
    if show_cut:
        label = f"k = {k} (tinggi {idn(threshold)})"
        if vertical:
            fig.add_hline(y=threshold, line_dash="dash", line_color=COLOR["text"], line_width=1,
                          annotation_text=label, annotation_position="top right")
        else:
            fig.add_vline(x=threshold, line_dash="dash", line_color=COLOR["text"], line_width=1,
                          annotation_text=label, annotation_position="top")
    if color_clusters:
        for c in range(1, k + 1):
            fig.add_trace(go.Scatter(x=[None], y=[None], mode="lines", name=f"Cluster {c}",
                                     line=dict(color=cluster_color(c), width=3)))
    fig.update_layout(hovermode="closest", showlegend=color_clusters and k <= 20)
    return _base(fig, title, height, legend="atas")
