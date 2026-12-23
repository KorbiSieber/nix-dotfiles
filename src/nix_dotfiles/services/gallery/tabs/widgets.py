"""Widgets: Streamlit's native elements under the installed theme."""

import datetime as dt
import time

import numpy as np
import pandas as pd
import streamlit as st

from nix_dotfiles.services.gallery.datagenerators.synthetic import (
    categories,
    time_series,
)


def _sidebar() -> None:
    with st.sidebar:
        st.header("Sidebar")
        st.write("Shows the `[theme.sidebar]` colours.")
        st.selectbox(
            "Sidebar select", ["Option A", "Option B", "Option C"], key="sb_select"
        )
        st.slider("Sidebar slider", 0, 100, 40, key="sb_slider")
        st.checkbox("Sidebar checkbox", value=True, key="sb_check")
        st.button("Sidebar button", key="sb_button")
        st.markdown("A [link](https://docs.streamlit.io) and some `inline code`.")


def _inputs() -> None:
    left, right = st.columns(2)
    with left:
        st.button("Primary button", type="primary")
        st.button("Secondary button")
        st.button("Tertiary button", type="tertiary")
        st.toggle("Toggle", value=True)
        st.checkbox("Checkbox", value=True)
        st.radio("Radio", ["Option A", "Option B", "Option C"], horizontal=True)
        st.selectbox("Selectbox", ["Option A", "Option B", "Option C", "Option D"])
        st.multiselect(
            "Multiselect",
            ["Option A", "Option B", "Option C", "Option D"],
            default=["Option A", "Option C"],
        )
        st.pills("Pills", ["Daily", "Weekly", "Monthly"], default="Weekly")
        st.segmented_control(
            "Segmented control", ["Light", "Dark", "Auto"], default="Light"
        )
    with right:
        st.slider("Slider", 0, 100, 60)
        st.slider("Range slider", 0, 100, (20, 75))
        st.select_slider("Select slider", ["XS", "S", "M", "L", "XL"], value="M")
        st.text_input("Text input", placeholder="Type something…")
        st.number_input("Number input", value=42)
        st.date_input("Date input", dt.date(2026, 12, 22))
        st.time_input("Time input", dt.time(9, 30))
        st.text_area("Text area", "Multi-line\ntext")
        st.color_picker("Color picker", "#1F3D2B")
        st.file_uploader("File uploader")


def _text_and_status() -> None:
    st.title("Title")
    st.header("Header", divider=True)
    st.subheader("Subheader")
    st.markdown(
        "Markdown with **bold**, *italic*, `code`, a [link](https://streamlit.io) and :green[colour]."
    )
    st.caption("A caption under the text.")
    st.code(
        "def greet(name: str) -> str:\n    return f'Hello, {name}!'", language="python"
    )
    st.latex(r"\int_0^1 x^2 \, dx = \tfrac{1}{3}")

    a, b, c = st.columns(3)
    a.metric("Revenue", "€ 12.4k", "+8 %")
    b.metric("Churn", "2.1 %", "-0.3 %", delta_color="inverse")
    c.metric("Users", "1 024", "0")

    st.success("Success message")
    st.info("Info message")
    st.warning("Warning message")
    st.error("Error message")
    st.progress(65, text="Progress 65 %")

    left, right = st.columns(2)
    if left.button("Run a spinner"):
        with st.spinner("Working…"):
            time.sleep(1.5)
        left.success("Done")
    if right.button("Show a toast"):
        st.toast("Hello from the toast", icon="🎨")


def _data_and_layout() -> None:
    df = time_series(n_series=4, n=8).round(2)
    st.subheader("dataframe")
    st.dataframe(df, width="stretch")
    st.subheader("data_editor")
    st.data_editor(categories().head(6).round(1), num_rows="dynamic", key="editor")
    st.subheader("table")
    st.table(pd.DataFrame(np.arange(12).reshape(3, 4), columns=list("ABCD")))
    st.subheader("json")
    st.json(
        {
            "name": "example",
            "enabled": True,
            "values": [1, 2, 3],
            "nested": {"key": "value", "count": 42},
        }
    )

    st.subheader("Layout")
    a, b, c = st.columns(3)
    a.write("Column one")
    b.write("Column two")
    c.write("Column three")
    with st.expander("Expander", expanded=True):
        st.write("Content inside an expander.")
    with st.container(border=True):
        st.write("A container with a border.")
    with st.popover("Popover"):
        st.write("Content inside a popover.")
        st.slider("Popover slider", 0, 10, 5)
    with st.form("form"):
        st.text_input("Name")
        st.selectbox("Choice", ["Option A", "Option B", "Option C"])
        if st.form_submit_button("Submit"):
            st.success("Submitted")


def page() -> None:
    st.title("Widgets")
    _sidebar()
    inputs, text, data = st.tabs(["Inputs", "Text & status", "Data & layout"])
    with inputs:
        _inputs()
    with text:
        _text_and_status()
    with data:
        _data_and_layout()
