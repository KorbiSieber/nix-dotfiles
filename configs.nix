# Registry of bundled config files. To add one: put the file under
# configs/<tool>/ and add an entry here. module.nix turns each entry into
# dotconfigs.<tool>.{enable,source} options.
#
#   source  the bundled file (the default for dotconfigs.<tool>.source)
#   target  where it is linked: relative to $HOME, or an absolute path
#           inside $HOME (as with config.xdg.configHome)
#
# Entry names must not depend on `config`; only the values may.
{ config, pkgs }:
{
  streamlit = {
    description = "Streamlit config (~/.streamlit/config.toml)";
    source = ./configs/streamlit/config.toml;
    target = ".streamlit/config.toml";
  };

  matplotlib = {
    description = "matplotlib config (matplotlibrc)";
    source = ./configs/matplotlib/matplotlibrc;
    # matplotlib reads $XDG_CONFIG_HOME/matplotlib on Linux, ~/.matplotlib on macOS.
    target =
      if pkgs.stdenv.hostPlatform.isDarwin then
        ".matplotlib/matplotlibrc"
      else
        "${config.xdg.configHome}/matplotlib/matplotlibrc";
  };

  ruff = {
    description = "ruff config (ruff.toml)";
    source = ./configs/ruff/ruff.toml;
    # ruff reads its user config from ~/.config/ruff on Linux and macOS alike.
    target = "${config.xdg.configHome}/ruff/ruff.toml";
  };

  plotly = {
    description = "plotly theme (IPython startup file)";
    source = ./configs/plotly/50-plotly-theme.py;
    # plotly has no rc file, so this sets the default template at IPython /
    # Jupyter start (uv run and uvx included), not in plain `python script.py`.
    # IPython ignores XDG: ~/.ipython on every platform.
    target = ".ipython/profile_default/startup/50-plotly-theme.py";
  };
}
