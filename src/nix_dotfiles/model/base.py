"""Building blocks shared by every part of the theme schema."""

import re
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict

_HEX = re.compile(r"#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})")


def _normalise_hex(value: str) -> str:
    """Accept #RGB / #RRGGBB (any case, '#' optional) and return #RRGGBB upper case."""
    match = _HEX.fullmatch(value.strip())
    if match is None:
        raise ValueError(f"not a hex colour: {value!r} (expected #RGB or #RRGGBB)")
    digits = match.group(1)
    if len(digits) == 3:
        digits = "".join(c * 2 for c in digits)
    return "#" + digits.upper()


HexColor = Annotated[str, AfterValidator(_normalise_hex)]


class StrictModel(BaseModel):
    """Base for every schema model: unknown keys are errors, instances are immutable."""

    model_config = ConfigDict(extra="forbid", frozen=True)
