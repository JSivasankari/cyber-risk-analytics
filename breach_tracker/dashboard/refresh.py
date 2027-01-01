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
        st.rerun()
