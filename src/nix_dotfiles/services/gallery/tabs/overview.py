"""Overview: the palette and fonts from theme.yaml, and which config files are in effect."""

from pathlib import Path

import matplotlib as mpl
import streamlit as st
from matplotlib.colorbar import Colorbar
from matplotlib.colors import Normalize
from matplotlib.figure import Figure

from nix_dotfiles.model import Font
from nix_dotfiles.services.gallery.theme import load_theme, ramp_colormap, theme_path


def _swatch(colour: str, label: str) -> str:
    return (
        f'<div style="display:flex;align-items:center;gap:0.6rem;margin:0.2rem 0">'
        f'<div style="width:2.4rem;height:1.6rem;border-radius:4px;background:{colour};'
        f'border:1px solid rgba(0,0,0,0.15)"></div>'
        f"<div><b>{label}</b><br><code>{colour}</code></div></div>"
    )


def _strip(colours: list[str]) -> str:
    cells = "".join(
        f'<div title="{c}" style="flex:1;height:2.6rem;background:{c}"></div>'
        for c in colours
    )
    return f'<div style="display:flex;border-radius:4px;overflow:hidden;border:1px solid rgba(0,0,0,0.15)">{cells}</div>'


def _font_sample(name: str, font: Font) -> str:
    family = ", ".join(f'"{f}"' for f in font.stack) + f", {font.generic}"
    return (
        # single-quoted attribute: the family list itself contains double quotes
        f"<p style='font-family:{family};font-size:1.25rem;margin:0.2rem 0'>"
        f"<b>{name}</b>: The quick brown fox jumps over the lazy dog. 0123456789</p>"
        f"<small><code>{font.generic}</code>: {', '.join(font.stack)}</small>"
    )


def _ramp_colorbar(cmap) -> Figure:
    fig = Figure(figsize=(7, 1.1))
    ax = fig.subplots()
    Colorbar(
        ax,
        cmap=cmap,
        norm=Normalize(0, 1),
        orientation="horizontal",
        label="sequential ramp",
    )
    return fig


def _config_status() -> None:
    st.subheader("Config in effect")
    mpl_rc = Path(mpl.matplotlib_fname())
    st_user = Path.home() / ".streamlit" / "config.toml"
    st_local = Path.cwd() / ".streamlit" / "config.toml"

    rows = [
        ("matplotlibrc", f"`{mpl_rc}`", "matplotlib/mpl-data" not in str(mpl_rc)),
        ("Streamlit user config", f"`{st_user}`", st_user.exists()),
        ("theme.yaml (palette below)", f"`{theme_path()}`", theme_path().exists()),
    ]
    for name, where, ok in rows:
        (st.success if ok else st.warning)(
            f"**{name}**: {where}", icon="✅" if ok else "⚠️"
        )
    if st_local.exists():
        st.warning(
            f"`{st_local}` exists and overrides the user config per key. "
            "Start the gallery from another folder to see the installed theme only.",
            icon="⚠️",
        )
    st.caption(
        "Plotly charts use Streamlit's theme (from config.toml), not the plotly template. "
        "A matplotlibrc inside mpl-data means matplotlib fell back to its defaults."
    )


def page() -> None:
    st.title("Theme gallery")
    st.write(
        "Everything in this app is styled by the **installed** dotfiles. "
        "The swatches below come from `theme.yaml`, so you can compare them with what you see."
    )
    _config_status()

    theme = load_theme()
    if theme is None:
        return
    colors = theme.colors

    st.subheader("Roles")
    roles = {
        "background": colors.background,
        "secondary background": colors.secondary_background,
        "text": colors.text,
        "primary": colors.primary,
        "link": colors.link,
        "border": colors.border,
        "grid": colors.grid,
        "code background": colors.code_background,
    }
    columns = st.columns(4)
    for i, (label, colour) in enumerate(roles.items()):
        columns[i % 4].markdown(_swatch(colour, label), unsafe_allow_html=True)

    st.subheader("Categorical")
    st.markdown(_strip(colors.categorical), unsafe_allow_html=True)

    st.subheader("Sequential")
    st.markdown(_strip(colors.sequential), unsafe_allow_html=True)
    st.pyplot(_ramp_colorbar(ramp_colormap(theme)))

    st.subheader("Fonts")
    for name, font in (
        ("Body", theme.fonts.body),
        ("Heading", theme.fonts.heading),
        ("Code", theme.fonts.code),
    ):
        st.markdown(_font_sample(name, font), unsafe_allow_html=True)
