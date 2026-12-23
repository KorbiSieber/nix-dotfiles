"""theme -> plotly template JSON (load with `pio.templates[name] = go.layout.Template(json)`)."""

import json

from nix_dotfiles.model import Font, Theme
from nix_dotfiles.services.config.templating import render as render_template


def css_font_family(font: Font) -> str:
    """A CSS font-family list: the stack, quoted where needed, then the generic family."""
    names = [f'"{name}"' if " " in name else name for name in font.stack]
    if font.generic not in font.stack:
        names.append(font.generic)
    return ", ".join(names)


def render(theme: Theme) -> str:
    sequential = theme.colors.sequential
    last = len(sequential) - 1
    text = render_template(
        "plotly-template.json.j2",
        colors=theme.colors,
        fonts=theme.fonts,
        body_family=css_font_family(theme.fonts.body),
        heading_family=css_font_family(theme.fonts.heading),
        colorscale=[[round(i / last, 4), color] for i, color in enumerate(sequential)],
        plotly=theme.plotly,
    )
    json.loads(text)  # raises JSONDecodeError if the template broke the syntax
    return text
