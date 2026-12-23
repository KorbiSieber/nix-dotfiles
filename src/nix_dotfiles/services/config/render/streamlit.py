"""theme -> Streamlit config.toml."""

import tomllib

from nix_dotfiles.model import Theme
from nix_dotfiles.services.config.templating import render as render_template


def render(theme: Theme) -> str:
    text = render_template(
        "config.toml.j2",
        colors=theme.colors,
        fonts=theme.fonts,
        st=theme.streamlit,
    )
    tomllib.loads(text)  # raises TOMLDecodeError if the template broke the syntax
    return text
