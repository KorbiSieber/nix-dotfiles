"""Plotly: every gallery chart under Streamlit's theme (from the installed config.toml)."""

import streamlit as st

from nix_dotfiles.services.gallery.datagenerators import synthetic as data
from nix_dotfiles.services.gallery.plots.plotly import charts


def _grid(figures: list) -> None:
    for start in range(0, len(figures), 2):
        for column, fig in zip(st.columns(2), figures[start : start + 2], strict=False):
            column.plotly_chart(fig)


def page() -> None:
    st.title("Plotly")
    st.caption(
        '`st.plotly_chart(theme="streamlit")`: colours, fonts and backgrounds come from '
        "chartCategoricalColors, chartSequentialColors and the rest of config.toml."
    )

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

    st.subheader("Colour scales")
    _grid([charts.heatmap(surface), charts.contour(surface)])

    st.subheader("Subplots")
    st.plotly_chart(charts.subplots(series, clusters, dists, cats))
