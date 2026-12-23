"""Jinja2 environment shared by the framework renderers."""

import json
from functools import cache

from jinja2 import Environment, PackageLoader, StrictUndefined

HEADER = "Generated from theme.yaml by `nix-dotfiles render`. Do not edit by hand."


def toml_value(value: object) -> str:
    """Render a Python scalar or list as a TOML value."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int | float):
        return repr(value)
    if isinstance(value, str):
        return json.dumps(value)  # a JSON string is a valid TOML basic string
    if isinstance(value, list | tuple):
        return "[" + ", ".join(toml_value(v) for v in value) + "]"
    raise TypeError(f"cannot render {type(value).__name__} as TOML: {value!r}")


def mpl_color(value: str) -> str:
    """matplotlibrc treats '#' as a comment, so colours go in without it."""
    return value.removeprefix("#")


def mpl_bool(value: bool) -> str:
    return "True" if value else "False"


@cache
def environment() -> Environment:
    env = Environment(
        loader=PackageLoader("nix_dotfiles.services.config", "templates"),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
        trim_blocks=True,
        lstrip_blocks=True,
        autoescape=False,
    )
    env.filters["toml"] = toml_value
    env.filters["mpl_color"] = mpl_color
    env.filters["mpl_bool"] = mpl_bool
    env.globals["HEADER"] = HEADER
    return env


def render(template: str, **context: object) -> str:
    return environment().get_template(template).render(**context)
