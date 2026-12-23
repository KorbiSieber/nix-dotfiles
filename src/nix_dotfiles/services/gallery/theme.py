"""theme.yaml inside the gallery.

The gallery styles itself through the *installed* dotfiles; theme.yaml is only
read to show the palette and to build a matplotlib colormap from the ramp.
`nix-dotfiles gallery` passes its path after `--` (`streamlit run app.py -- --theme X`).
"""

import argparse
import sys
from pathlib import Path

import streamlit as st
from matplotlib.colors import ListedColormap
from pydantic import ValidationError

from nix_dotfiles.services.config.loader import DesignConfigLoader


def theme_path() -> Path:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--theme", type=Path, default=Path("theme.yaml"))
    args, _ = parser.parse_known_args(sys.argv[1:])
    return args.theme.resolve()


@st.cache_resource
def _load(path: Path, mtime: float) -> DesignConfigLoader:
    """Cached per (path, mtime), so editing theme.yaml invalidates the cache."""
    return DesignConfigLoader.from_yaml(path)


def load_theme() -> DesignConfigLoader | None:
    """The theme, or None (with an error shown) when it's missing or invalid."""
    path = theme_path()
    try:
        return _load(path, path.stat().st_mtime)
    except FileNotFoundError:
        st.error(f"Theme file not found: `{path}`")
    except ValidationError as error:
        st.error(f"Theme file `{path}` is invalid:\n\n```\n{error}\n```")
    return None


def ramp_colormap(theme: DesignConfigLoader) -> ListedColormap:
    """The 10-step sequential ramp as a matplotlib colormap (light to dark)."""
    return ListedColormap(theme.colors.sequential, name="theme-sequential")
