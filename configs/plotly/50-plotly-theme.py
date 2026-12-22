"""IPython startup file: make the "old money" plotly template the default.

Runs in IPython and every Jupyter kernel (uv run, uvx and VS Code notebooks
included). Plain `python script.py` runs don't load it. Does nothing if
plotly isn't installed in the kernel's environment.
"""

try:
    import plotly.graph_objects as go
    import plotly.io as pio
except ImportError:
    pass
else:
    _INK = "#2B2A26"  # warm charcoal
    _PAPER = "#F5F0E1"  # cream / ivory
    _BRASS = "#C9B98A"  # muted brass
    _GRID = "#E3D9BF"

    # forest, oxblood, brass, navy, tobacco, sage (Streamlit and matplotlib too)
    _CATEGORICAL = ["#1F3D2B", "#7A1F2B", "#B08D57", "#2E4A62", "#6B5B3E", "#8A9A5B"]
    # cream -> brass -> forest, light to dark (Streamlit chartSequentialColors)
    _SEQUENTIAL = [
        "#F5F0E1",
        "#E6DCC0",
        "#D5C69C",
        "#C2AE7A",
        "#A89A63",
        "#8A8A55",
        "#68784A",
        "#4A6340",
        "#335036",
        "#1F3D2B",
    ]

    _axis = {
        "gridcolor": _GRID,
        "linecolor": _BRASS,
        "tickcolor": _BRASS,
        "zeroline": False,
        "showline": True,
        "ticks": "outside",
    }

    pio.templates["oldmoney"] = go.layout.Template(
        layout={
            "paper_bgcolor": _PAPER,
            "plot_bgcolor": _PAPER,
            "font": {"family": 'Georgia, "Times New Roman", serif', "color": _INK},
            "colorway": _CATEGORICAL,
            "colorscale": {"sequential": _SEQUENTIAL},
            "xaxis": _axis,
            "yaxis": _axis,
            "title": {"x": 0, "xanchor": "left"},
            "legend": {"bgcolor": "rgba(0,0,0,0)"},
        }
    )
    pio.templates.default = "plotly_white+oldmoney"
