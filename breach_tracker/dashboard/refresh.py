<<<<<<< HEAD
"""'Refresh Data' button: re-run the pipeline and reload the app."""
import datetime
import os
import subprocess
import sys

import streamlit as st

from breach_tracker.config import ROOT


def top_bar():
    """Last-refreshed caption at the page top."""
    now = datetime.datetime.now().strftime('%d %B %Y, %I:%M %p')
    st.caption(f"Last refreshed: {now}")


def sidebar_button():
    """Refresh button in the sidebar, with a spinner and error report."""
    if st.session_state.pop("refreshed", False):
        st.sidebar.success("✅ Data updated!")
    if st.sidebar.button("🔄 Refresh Data"):
        try:
            with st.spinner("Fetching latest breaches..."):
                subprocess.run([sys.executable, "run_pipeline.py"], cwd=ROOT,
                               check=True, capture_output=True, timeout=300,
                               env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        except subprocess.SubprocessError as err:
            detail = (err.stderr or b"").decode(errors="replace")[-500:]
            st.sidebar.error(f"Refresh failed. {detail}")
            return
        st.cache_data.clear()
        st.session_state["refreshed"] = True
=======
"""'Refresh Data' buttons: re-run the pipeline and reload the app."""
import datetime
import subprocess

import streamlit as st


def top_bar():
    """Last-refreshed caption and a refresh button at the page top."""
    now = datetime.datetime.now().strftime('%d %B %Y, %I:%M %p')
    st.caption(f"Last refreshed: {now}")

    if st.button("🔄 Refresh Data"):
        subprocess.run(["python", "run_pipeline.py"])
        st.cache_data.clear()
        st.rerun()


def sidebar_button():
    """Refresh button in the sidebar, with a spinner and success note."""
    if st.sidebar.button("🔄 Refresh Data"):
        with st.spinner("Fetching latest breaches..."):
            subprocess.run(["python", "run_pipeline.py"])
            st.cache_data.clear()
        st.success("✅ Data updated!")
>>>>>>> df68a00172aae6de9cc68fef04741d09287882ff
        st.rerun()
