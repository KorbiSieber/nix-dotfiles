"""Matplotlib: every gallery chart under the installed matplotlibrc."""

import matplotlib as mpl
import streamlit as st

from nix_dotfiles.services.gallery.datagenerators import synthetic as data
from nix_dotfiles.services.gallery.plots.matplotlib import charts
from nix_dotfiles.services.gallery.theme import load_theme, ramp_colormap


def _grid(figures: list) -> None:
    for start in range(0, len(figures), 2):
        for column, fig in zip(st.columns(2), figures[start : start + 2], strict=False):
            column.pyplot(fig)


def page() -> None:
    st.title("Matplotlib")
    st.caption(f"rcParams from `{mpl.matplotlib_fname()}`")

    series, cats = data.time_series(), data.categories()
    clusters, dists, surface = data.clusters(), data.distributions(), data.surface()

    _grid(
        [
            charts.line(series),
            charts.scatter(clusters),
            charts.bars(cats),
            charts.stacked_bars(cats),
            charts.histogram(dists),
            charts.box(dists),
            charts.area(cats),
            charts.pie(cats),
        ]
    )

    st.subheader("Colormaps")
    default = mpl.rcParams["image.cmap"]
    st.write(
        f"Left: the rc default colormap (`{default}`), which is what you get without passing `cmap`. "
        "Right: the theme's sequential ramp as a `ListedColormap`."
    )
    theme = load_theme()
    # Without a readable theme.yaml the right column falls back to the rc default too.
    ramp = ramp_colormap(theme) if theme else None
    ramp_name = "theme ramp" if ramp else f"{default} (no theme.yaml)"
    _grid(
        [
            charts.heatmap(surface, title=f"Heatmap: {default}"),
            charts.heatmap(surface, cmap=ramp, title=f"Heatmap: {ramp_name}"),
            charts.contour(surface, title=f"Contour: {default}"),
            charts.contour(surface, cmap=ramp, title=f"Contour: {ramp_name}"),
        ]
    )

    st.subheader("Subplots")
    st.pyplot(charts.subplots(series, clusters, dists, cats))
