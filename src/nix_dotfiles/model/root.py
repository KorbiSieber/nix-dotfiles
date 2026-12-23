"""The root of the theme.yaml schema.

The top level holds semantic roles (colors, fonts) that every framework maps
to its own keys; the `matplotlib`, `plotly` and `streamlit` sections hold the
settings only that framework has.
"""

from typing import Literal

from pydantic import Field, field_validator

from nix_dotfiles.model.base import HexColor, StrictModel
from nix_dotfiles.model.matplotlib import Matplotlib
from nix_dotfiles.model.plotly import Plotly
from nix_dotfiles.model.streamlit import Streamlit


class Colors(StrictModel):
    background: HexColor
    secondary_background: HexColor
    text: HexColor
    primary: HexColor
    link: HexColor
    border: HexColor
    grid: HexColor
    code_background: HexColor
    categorical: list[HexColor] = Field(min_length=1)
    # Streamlit's chartSequentialColors needs exactly ten.
    sequential: list[HexColor] = Field(min_length=10, max_length=10)


# The generic families Streamlit accepts without loading Google Fonts.
GenericFamily = Literal["serif", "sans-serif", "monospace"]


class Font(StrictModel):
    generic: GenericFamily
    stack: list[str] = Field(min_length=1)

    @field_validator("stack")
    @classmethod
    def _strip(cls, stack: list[str]) -> list[str]:
        return [name.strip() for name in stack]


class Fonts(StrictModel):
    body: Font
    heading: Font
    code: Font
    size: int | float = Field(gt=0)


class Theme(StrictModel):
    colors: Colors
    fonts: Fonts
    matplotlib: Matplotlib
    plotly: Plotly
    streamlit: Streamlit
