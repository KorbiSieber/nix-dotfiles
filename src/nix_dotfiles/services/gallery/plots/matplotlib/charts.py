"""Gallery charts in matplotlib.

Built on `matplotlib.figure.Figure` (not pyplot), so there's no global state and
every figure follows the rcParams in effect, i.e. the installed matplotlibrc.
"""

import numpy as np
import pandas as pd
from matplotlib.colors import Colormap
from matplotlib.figure import Figure

from nix_dotfiles.services.gallery.datagenerators.synthetic import Surface

FIGSIZE = (6.4, 4.0)


def _figure() -> Figure:
    return Figure(figsize=FIGSIZE)


def line(df: pd.DataFrame) -> Figure:
    fig = _figure()
    ax = fig.subplots()
    for column in df.columns:
        ax.plot(df.index, df[column], label=column)
    ax.set_title("Line: one series per cycle colour")
    ax.set_xlabel("Date")
    ax.set_ylabel("Value")
    ax.legend(ncols=3)
    fig.autofmt_xdate()
    return fig


def _bar_table(df: pd.DataFrame) -> pd.DataFrame:
    groups = list(dict.fromkeys(df["group"]))  # keep generator order, not alphabetical
    return df.pivot(index="group", columns="series", values="value").loc[groups]


def bars(df: pd.DataFrame) -> Figure:
    table = _bar_table(df)
    fig = _figure()
    ax = fig.subplots()
    width = 0.8 / len(table.columns)
    positions = np.arange(len(table.index))
    for i, column in enumerate(table.columns):
        ax.bar(positions + i * width, table[column], width, label=column)
    ax.set_xticks(positions + width * (len(table.columns) - 1) / 2, table.index)
    ax.set_title("Grouped bars")
    ax.legend(title="Year")
    return fig


def stacked_bars(df: pd.DataFrame) -> Figure:
    table = _bar_table(df)
    fig = _figure()
    ax = fig.subplots()
    bottom = np.zeros(len(table.index))
    for column in table.columns:
        ax.bar(table.index, table[column], bottom=bottom, label=column)
        bottom += table[column].to_numpy()
    ax.set_title("Stacked bars")
    ax.legend(title="Year")
    return fig


def scatter(df: pd.DataFrame) -> Figure:
    fig = _figure()
    ax = fig.subplots()
    for name, group in df.groupby("cluster"):
        ax.scatter(group["x"], group["y"], s=group["size"], alpha=0.75, label=name)
    ax.set_title("Scatter by cluster")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend()
    return fig


def histogram(df: pd.DataFrame) -> Figure:
    fig = _figure()
    ax = fig.subplots()
    bins = np.linspace(df["value"].min(), df["value"].max(), 40)
    for name, group in df.groupby("series", sort=False):
        ax.hist(group["value"], bins=bins, alpha=0.6, label=name)
    ax.set_title("Overlaid histograms")
    ax.set_xlabel("Value")
    ax.set_ylabel("Count")
    ax.legend()
    return fig


def heatmap(
    surface: Surface, cmap: str | Colormap | None = None, title: str = "Heatmap"
) -> Figure:
    fig = _figure()
    ax = fig.subplots()
    mesh = ax.pcolormesh(surface.x, surface.y, surface.z, cmap=cmap, shading="auto")
    fig.colorbar(mesh, ax=ax, label="z")
    ax.set_title(title)
    ax.grid(False)
    return fig


def contour(
    surface: Surface, cmap: str | Colormap | None = None, title: str = "Contour"
) -> Figure:
    fig = _figure()
    ax = fig.subplots()
    filled = ax.contourf(surface.x, surface.y, surface.z, levels=12, cmap=cmap)
    ax.contour(
        surface.x,
        surface.y,
        surface.z,
        levels=12,
        colors="white",
        linewidths=0.4,
        alpha=0.6,
    )
    fig.colorbar(filled, ax=ax, label="z")
    ax.set_title(title)
    ax.grid(False)
    return fig


def area(df: pd.DataFrame) -> Figure:
    table = df.pivot(index="series", columns="group", values="value")
    fig = _figure()
    ax = fig.subplots()
    ax.stackplot(table.index, table.T.to_numpy(), labels=table.columns, alpha=0.9)
    ax.set_title("Stacked area by region")
    ax.set_xlabel("Year")
    ax.legend(loc="upper left", ncols=3)
    return fig


def pie(df: pd.DataFrame) -> Figure:
    totals = df.groupby("group", sort=False)["value"].sum()
    fig = _figure()
    ax = fig.subplots()
    ax.pie(
        totals,
        labels=totals.index,
        autopct="%1.0f%%",
        startangle=90,
        wedgeprops={"width": 0.45},
    )
    ax.set_title("Donut: share by region")
    return fig


def box(df: pd.DataFrame) -> Figure:
    names = list(dict.fromkeys(df["series"]))
    fig = _figure()
    ax = fig.subplots()
    ax.boxplot(
        [df.loc[df["series"] == name, "value"] for name in names],
        tick_labels=names,
        patch_artist=True,
    )
    ax.set_title("Box plots")
    ax.set_ylabel("Value")
    return fig


def subplots(
    series: pd.DataFrame,
    clusters: pd.DataFrame,
    dists: pd.DataFrame,
    cats: pd.DataFrame,
) -> Figure:
    fig = Figure(figsize=(FIGSIZE[0] * 1.6, FIGSIZE[1] * 1.6))
    fig.suptitle("2x2 subplots")
    (a, b), (c, d) = fig.subplots(2, 2)

    for column in series.columns[:3]:
        a.plot(series.index, series[column], label=column)
    a.set_title("Lines")
    a.legend()
    a.tick_params(axis="x", labelrotation=30)

    for name, group in clusters.groupby("cluster"):
        b.scatter(group["x"], group["y"], s=10, label=name)
    b.set_title("Scatter")

    for name, group in dists.groupby("series", sort=False):
        c.hist(group["value"], bins=30, alpha=0.6, label=name)
    c.set_title("Histogram")
    c.legend()

    totals = cats.groupby("group", sort=False)["value"].sum()
    d.barh(totals.index, totals)
    d.set_title("Horizontal bars")
    return fig
