"""IPython startup file: make the theme's plotly template the default.

The template is embedded below as JSON. To update it, run
`uv run nix-dotfiles render --out build` and paste build/plotly/template.json
between the triple quotes, unchanged: it's a raw string parsed with json.loads,
so JSON's true/false and escaped quotes work as they are.

Runs in IPython and every Jupyter kernel (uv run, uvx and VS Code notebooks
included); plain `python script.py` runs don't load it. Does nothing if plotly
isn't installed in the kernel's environment. No names leak into your session.
"""

# ---- paste build/plotly/template.json here (from `nix-dotfiles render`) ----
_TEMPLATE_JSON = r"""
{
  "layout": {
    "paper_bgcolor": "#FFFFFF",
    "plot_bgcolor": "#FFFFFF",
    "font": {
      "family": "Geist, Inter, \"Helvetica Neue\", Arial, \"Liberation Sans\", \"DejaVu Sans\", sans-serif",
      "size": 11,
      "color": "#161616"
    },
    "colorway": ["#FC5555", "#3E46D9", "#01A797", "#965804", "#876CB0", "#005582"],
    "colorscale": {
      "sequential": [[0.0, "#FFF1F1"], [0.1111, "#FFCFD0"], [0.2222, "#FFACAB"], [0.3333, "#FF8482"], [0.4444, "#FC5555"], [0.5556, "#DF3F42"], [0.6667, "#BE2F34"], [0.7778, "#9D2228"], [0.8889, "#7C181E"], [1.0, "#5B1115"]]
    },
    "xaxis": {"gridcolor": "#E2E2E2", "linecolor": "#161616", "showline": true, "tickcolor": "#161616", "ticks": "outside", "zeroline": false},
    "yaxis": {"gridcolor": "#E2E2E2", "linecolor": "#161616", "showline": true, "tickcolor": "#161616", "ticks": "outside", "zeroline": false},
    "title": {
      "x": 0,
      "xanchor": "left",
      "font": {"family": "Geist, Inter, \"Helvetica Neue\", Arial, \"Liberation Sans\", \"DejaVu Sans\", sans-serif"}
    },
    "legend": {"bgcolor": "rgba(0,0,0,0)"}
  }
}
"""
# ---- end of pasted template ----


def _load_plotly_theme(template_json: str) -> None:
    import json

    try:
        import plotly.graph_objects as go
        import plotly.io as pio
    except ImportError:
        return

    pio.templates["default"] = go.layout.Template(json.loads(template_json))
    # plotly_white as the base, our template layered on top.
    pio.templates.default = "plotly_white+default"


_load_plotly_theme(_TEMPLATE_JSON)
del _load_plotly_theme, _TEMPLATE_JSON
