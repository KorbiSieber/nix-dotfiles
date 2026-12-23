from pathlib import Path
from typing import Self

import yaml

from nix_dotfiles.model import Theme
from nix_dotfiles.services.config.render import matplotlib, plotly, streamlit


class DesignConfigLoader(Theme):
    """theme.yaml as a validated model that renders each framework's config file."""

    @classmethod
    def from_yaml(cls, yaml_path: Path) -> Self:
        data = yaml.safe_load(Path(yaml_path).read_text(encoding="utf-8"))
        return cls.model_validate(data)

    def to_matplotlib(self) -> str:
        return matplotlib.render(self)

    def to_plotly(self) -> str:
        return plotly.render(self)

    def to_streamlit(self) -> str:
        return streamlit.render(self)

    def write_all(self, out_dir: Path) -> list[Path]:
        """Render every file first, then write them under out_dir (mirroring configs/)."""
        rendered = {
            Path("matplotlib/matplotlibrc"): self.to_matplotlib(),
            Path("plotly/template.json"): self.to_plotly(),
            Path("streamlit/config.toml"): self.to_streamlit(),
        }
        written = []
        for relative, text in rendered.items():
            path = Path(out_dir) / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            written.append(path)
        return written
