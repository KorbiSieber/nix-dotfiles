"""Theme gallery: `nix-dotfiles gallery` runs this with `streamlit run`."""

import streamlit as st

from nix_dotfiles.services.gallery.tabs import matplotlib, overview, plotly, widgets

st.set_page_config(page_title="Theme gallery", page_icon="🎨", layout="wide")

st.navigation(
    [
        st.Page(
            overview.page,
            title="Overview",
            icon=":material/palette:",
            url_path="overview",
            default=True,
        ),
        st.Page(
            widgets.page, title="Widgets", icon=":material/widgets:", url_path="widgets"
        ),
        st.Page(
            matplotlib.page,
            title="Matplotlib",
            icon=":material/show_chart:",
            url_path="matplotlib",
        ),
        st.Page(
            plotly.page, title="Plotly", icon=":material/insights:", url_path="plotly"
        ),
    ]
).run()
