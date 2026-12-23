"""The `matplotlib:` section of theme.yaml: settings only matplotlib has."""

from typing import Literal

from pydantic import Field

from nix_dotfiles.model.base import StrictModel

Spine = Literal["top", "right", "bottom", "left"]


class MplFigure(StrictModel):
    dpi: int = Field(gt=0)
    constrained_layout: bool


class MplSavefig(StrictModel):
    dpi: int = Field(gt=0)
    bbox: Literal["tight", "standard"]


class MplAxes(StrictModel):
    linewidth: float = Field(ge=0)
    title_location: Literal["left", "center", "right"]
    title_weight: Literal["normal", "bold", "light"]
    hide_spines: list[Spine] = Field(default_factory=list)
    grid: bool


class MplGrid(StrictModel):
    linewidth: float = Field(ge=0)


class MplLines(StrictModel):
    linewidth: float = Field(ge=0)


class Matplotlib(StrictModel):
    figure: MplFigure
    savefig: MplSavefig
    axes: MplAxes
    grid: MplGrid
    lines: MplLines
    mathtext_fontset: Literal[
        "dejavusans", "dejavuserif", "cm", "stix", "stixsans", "custom"
    ]
