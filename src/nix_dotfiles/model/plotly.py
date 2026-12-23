"""The `plotly:` section of theme.yaml: settings only plotly has."""

from typing import Literal

from nix_dotfiles.model.base import StrictModel


class PlotlyAxis(StrictModel):
    showline: bool
    zeroline: bool
    ticks: Literal["outside", "inside", ""]


class Plotly(StrictModel):
    title_align: Literal["left", "center", "right"]
    axis: PlotlyAxis
