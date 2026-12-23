"""theme -> matplotlibrc."""

from nix_dotfiles.model import Theme
from nix_dotfiles.services.config.templating import render as render_template

# matplotlibrc key holding the font list for each generic family.
_FAMILY_KEY = {
    "serif": "font.serif",
    "sans-serif": "font.sans-serif",
    "monospace": "font.monospace",
}


def render(theme: Theme) -> str:
    fonts = theme.fonts
    # One list per generic family; the body font wins if code shares its family.
    font_lists = {_FAMILY_KEY[fonts.code.generic]: fonts.code.stack}
    font_lists[_FAMILY_KEY[fonts.body.generic]] = fonts.body.stack

    text = render_template(
        "matplotlibrc.j2",
        colors=theme.colors,
        fonts=fonts,
        font_lists=font_lists,
        mpl=theme.matplotlib,
        all_spines=["top", "right", "bottom", "left"],
    )
    _check(text)
    return text


def _check(text: str) -> None:
    """Every non-blank, non-comment line must be `key: value`."""
    for number, line in enumerate(text.splitlines(), start=1):
        content = line.split("#", 1)[0].strip()
        if not content:
            continue
        key, sep, value = content.partition(":")
        if not sep or not key.strip() or not value.strip():
            raise ValueError(
                f"rendered matplotlibrc line {number} is not `key: value`: {line!r}"
            )
