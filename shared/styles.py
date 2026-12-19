# ---------------------------------------------------------------------------
# Colors and CSS loader
# ---------------------------------------------------------------------------
# The colors are named once here, so every page uses the same ones.
# The CSS itself lives in separate .css files in this folder.

from pathlib import Path

import streamlit as st

BLUE = "#2563eb"
GREEN = "#16a34a"
AMBER = "#d97706"
ORANGE = "#ea580c"
PURPLE = "#7c3aed"
SLATE = "#64748b"

# The folder where this file (and the .css files) live.
SHARED_DIR = Path(__file__).resolve().parent


def inject_css(*names):
    # Read one or more CSS files (for example "base", "app") and add them to the page.
    parts = []
    for name in names:
        parts.append((SHARED_DIR / f"{name}.css").read_text(encoding="utf-8"))

    css = "\n".join(parts)
    # Remove empty lines, because Streamlit's markdown can break HTML that has empty lines.
    css = "\n".join(line for line in css.splitlines() if line.strip())

    st.markdown(f"<style>\n{css}\n</style>", unsafe_allow_html=True)
