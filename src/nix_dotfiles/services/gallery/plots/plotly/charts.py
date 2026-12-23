"""Gallery charts in plotly.

No colours or templates are set here: `st.plotly_chart` applies Streamlit's
theme, which takes chartCategoricalColors / chartSequentialColors, fonts and
backgrounds from the installed config.toml.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from nix_dotfiles.services.gallery.datagenerators.synthetic import Surface


def line(df: pd.DataFrame) -> go.Figure:
    long = df.reset_index().melt(id_vars="date", var_name="series", value_name="value")
    return px.line(
        long,
        x="date",
        y="value",
        color="series",
        title="Line: one series per categorical colour",
    )


def bars(df: pd.DataFrame) -> go.Figure:
    fig = px.bar(
        df, x="group", y="value", color="series", barmode="group", title="Grouped bars"
    )
    fig.update_layout(legend_title_text="Year")
    return fig


def stacked_bars(df: pd.DataFrame) -> go.Figure:
    fig = px.bar(
        df, x="group", y="value", color="series", barmode="stack", title="Stacked bars"
    )
    fig.update_layout(legend_title_text="Year")
    return fig


def scatter(df: pd.DataFrame) -> go.Figure:
    return px.scatter(
        df,
        x="x",
        y="y",
        color="cluster",
        size="size",
        opacity=0.75,
        title="Scatter by cluster",
    )


def histogram(df: pd.DataFrame) -> go.Figure:
    fig = px.histogram(
        df,
        x="value",
        color="series",
        nbins=40,
        opacity=0.6,
        title="Overlaid histograms",
    )
    fig.update_layout(barmode="overlay")
    return fig


def heatmap(surface: Surface) -> go.Figure:
    fig = go.Figure(
        go.Heatmap(
            x=surface.x, y=surface.y, z=surface.z, colorbar={"title": {"text": "z"}}
        )
    )
    fig.update_layout(title="Heatmap")
    return fig


def contour(surface: Surface) -> go.Figure:
    fig = go.Figure(
        go.Contour(
            x=surface.x,
            y=surface.y,
            z=surface.z,
            ncontours=12,
            colorbar={"title": {"text": "z"}},
        )
    )
    fig.update_layout(title="Contour")
    return fig


def area(df: pd.DataFrame) -> go.Figure:
    return px.area(
        df,
        x="series",
        y="value",
        color="group",
        title="Stacked area by region",
        labels={"series": "Year"},
    )


def pie(df: pd.DataFrame) -> go.Figure:
    totals = df.groupby("group", sort=False, as_index=False)["value"].sum()
    return px.pie(
        totals, names="group", values="value", hole=0.45, title="Donut: share by region"
    )


def box(df: pd.DataFrame) -> go.Figure:
    return px.box(df, x="series", y="value", color="series", title="Box plots")


def subplots(
    series: pd.DataFrame,
    clusters: pd.DataFrame,
    dists: pd.DataFrame,
    cats: pd.DataFrame,
) -> go.Figure:
    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=("Lines", "Scatter", "Histogram", "Horizontal bars"),
    )
    for column in series.columns[:3]:
        fig.add_trace(
            go.Scatter(x=series.index, y=series[column], mode="lines", name=column),
            row=1,
            col=1,
        )
    for name, group in clusters.groupby("cluster"):
        fig.add_trace(
            go.Scatter(
                x=group["x"],
                y=group["y"],
                mode="markers",
                name=name,
                marker={"size": 5},
            ),
            row=1,
            col=2,
        )
    for name, group in dists.groupby("series", sort=False):
        fig.add_trace(
            go.Histogram(x=group["value"], name=name, opacity=0.6, nbinsx=30),
            row=2,
            col=1,
        )
    totals = cats.groupby("group", sort=False)["value"].sum()
    fig.add_trace(
        go.Bar(x=totals.to_numpy(), y=totals.index, orientation="h", name="Total"),
        row=2,
        col=2,
    )
    fig.update_layout(title="2x2 subplots", barmode="overlay", height=640)
    return fig
