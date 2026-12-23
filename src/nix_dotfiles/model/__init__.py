"""Pydantic schema for theme.yaml."""

from nix_dotfiles.model.base import HexColor, StrictModel
from nix_dotfiles.model.matplotlib import Matplotlib
from nix_dotfiles.model.plotly import Plotly
from nix_dotfiles.model.root import Colors, Font, Fonts, Theme
from nix_dotfiles.model.streamlit import Streamlit

__all__ = [
    "Colors",
    "Font",
    "Fonts",
    "HexColor",
    "Matplotlib",
    "Plotly",
    "Streamlit",
    "StrictModel",
    "Theme",
]
