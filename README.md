# Dotfile Config

Opinionated default config files as a Home Manager module. Each file in
[`configs/`](configs) is linked into place as is. (The repo name is from when
it only held the Streamlit config.)

| Tool | File | Linked to |
| --- | --- | --- |
| `streamlit` | [`configs/streamlit/config.toml`](configs/streamlit/config.toml) | `~/.streamlit/config.toml` |
| `matplotlib` | [`configs/matplotlib/matplotlibrc`](configs/matplotlib/matplotlibrc) | `$XDG_CONFIG_HOME/matplotlib/matplotlibrc` (`~/.matplotlib/matplotlibrc` on macOS) |
| `ruff` | [`configs/ruff/ruff.toml`](configs/ruff/ruff.toml) | `$XDG_CONFIG_HOME/ruff/ruff.toml` |
| `plotly` | [`configs/plotly/50-plotly-theme.py`](configs/plotly/50-plotly-theme.py) | `~/.ipython/profile_default/startup/50-plotly-theme.py` |

Streamlit, matplotlib and plotly share one theme: the same colours, the same
categorical palette, the same sequential ramp for continuous scales
(Streamlit's `chartSequentialColors`) and the same fonts. All three files are
generated from [`theme.yaml`](theme.yaml) (see [Theme](#theme) below). The
Streamlit config also turns off telemetry and serves headless (no browser pops
up); its fonts are Streamlit's built-in generic families, so nothing is loaded
from Google Fonts. The ruff config enables a moderate rule set (pyflakes,
isort, bugbear, pyupgrade, simplify, comprehensions, ruff's own rules) and
docstring code formatting.

A project's own `.streamlit/config.toml`, `matplotlibrc` or ruff config
still takes precedence; ruff ignores the user config entirely once a project
has one.

### Where the plotly theme applies

Plotly has no config file for styling, so the theme is set by an IPython
startup file. The template JSON is embedded in it; the file registers it as a
template and makes it the default.

- **Yes:** IPython, Jupyter and VS Code notebooks, including `uv run` and
  `uvx`. IPython finds the file in `~/.ipython` whichever environment it runs
  from, and it uses that environment's plotly. If plotly isn't installed
  there, the startup file does nothing.
- **Streamlit:** `st.plotly_chart` applies Streamlit's own theme, which takes
  its colours and fonts from the Streamlit config above.
- **No:** plain `python script.py` (`uv run` too) and marimo. Setting
  `pio.templates.default` yourself overrides the theme.

## Usage

```nix
# flake.nix
inputs.streamlit-config.url = "github:KorbiSieber/streamlit-config";
```

```nix
# Home Manager (standalone, or via home-manager.sharedModules on NixOS)
{ inputs, ... }:
{
  imports = [ inputs.streamlit-config.homeModules.default ];

  dotconfigs = {
    enable = true;                          # every config below defaults to this
    matplotlib.enable = false;              # optional: skip one
    streamlit.source = ./my-streamlit.toml; # optional: use your own file instead
  };
}
```

## Theme

[`theme.yaml`](theme.yaml) is the single source of truth for the Streamlit,
matplotlib and plotly files. A small Python tool (independent of the Nix
module) validates it and renders the three files:

```sh
uv run nix-dotfiles render --out build   # writes build/{matplotlib,plotly,streamlit}/…
cp build/matplotlib/matplotlibrc configs/matplotlib/
cp build/streamlit/config.toml configs/streamlit/
```

For plotly, paste `build/plotly/template.json` unchanged between the triple
quotes of `_TEMPLATE_JSON` in
[`configs/plotly/50-plotly-theme.py`](configs/plotly/50-plotly-theme.py).

To preview the installed theme, run the gallery, a Streamlit app with native
widgets, matplotlib charts and plotly charts:

```sh
uv run --group gallery nix-dotfiles gallery   # or: uv run --group gallery gallery
```

## Adding a config

1. Put the file under `configs/<tool>/`.
2. Add an entry to [`configs.nix`](configs.nix) with its `source` and
   `target` (relative to `$HOME`, or e.g. under `config.xdg.configHome`).

That gives you `dotconfigs.<tool>.enable` and `dotconfigs.<tool>.source`.
