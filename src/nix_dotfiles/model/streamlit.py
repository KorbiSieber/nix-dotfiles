"""The `streamlit:` section of theme.yaml: settings only Streamlit has."""

from typing import Literal

from pydantic import Field

from nix_dotfiles.model.base import HexColor, StrictModel


class StBrowser(StrictModel):
    gather_usage_stats: bool


class StServer(StrictModel):
    headless: bool
    port: int = Field(gt=0, lt=65536)


class StClient(StrictModel):
    toolbar_mode: Literal["auto", "developer", "viewer", "minimal"]


class StTheme(StrictModel):
    base: Literal["light", "dark"]
    show_widget_border: bool
    base_radius: str  # "none" | "small" | "medium" | "large" | "full" or a CSS length


class StSidebar(StrictModel):
    background: HexColor
    secondary_background: HexColor
    text: HexColor
    border: HexColor


class Streamlit(StrictModel):
    browser: StBrowser
    server: StServer
    client: StClient
    theme: StTheme
    sidebar: StSidebar
