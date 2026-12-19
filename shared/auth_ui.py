# ---------------------------------------------------------------------------
# Shared pieces for the login, create account and forgot password pages
# ---------------------------------------------------------------------------
# All three pages look alike (dark branding on the left, form on the right),
# so the common parts are written only once, here.

import base64
import re
from pathlib import Path

import streamlit as st

# The main project folder (one level above the "shared" folder).
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Only university emails are allowed.
ALLOWED_DOMAIN = "@kust.edu.pk"


# ---- Logo ----
def find_logo():
    # Look for ioc_logo.png / .jpg / .jpeg in the project folder or in an "assets" folder.
    for folder in (PROJECT_DIR, PROJECT_DIR / "assets"):
        for ext, mime in (("png", "png"), ("jpg", "jpeg"), ("jpeg", "jpeg")):
            path = folder / f"ioc_logo.{ext}"
            if path.exists():
                return path, mime
    return None, None


def logo_html():
    # The round logo area. If no logo file is found, show an empty circle.
    path, mime = find_logo()
    if path is None:
        return '<div class="logo-circle"><span class="logo-hint">Logo</span></div>'

    encoded = base64.b64encode(path.read_bytes()).decode()
    return (
        '<div class="logo-circle">'
        f'<img src="data:image/{mime};base64,{encoded}" alt="Institute of Computing logo">'
        "</div>"
    )


# ---- Left side (branding) ----
def show_left_panel():
    html = (
        '<div class="left-panel">'
        '<div class="color-strip">'
        '<div style="background:#2563eb"></div>'
        '<div style="background:#7c3aed"></div>'
        '<div style="background:#0d9488"></div>'
        '<div style="background:#ea580c"></div>'
        '<div style="background:#16a34a"></div>'
        "</div>"
        f"{logo_html()}"
        '<h1 class="app-title">Agentic FYP Progress Auditor</h1>'
        '<p class="app-tagline">Evidence-based progress monitoring<br>for Final Year Projects</p>'
        '<div class="tag-row">'
        '<span class="tag" style="background:#2563eb">Reports</span>'
        '<span class="tag" style="background:#0d9488">GitHub evidence</span>'
        '<span class="tag" style="background:#7c3aed">AI audit</span>'
        "</div>"
        '<div class="left-footer">Kohat University of Science &amp; Technology '
        "&nbsp;|&nbsp; Institute of Computing</div>"
        "</div>"
    )
    st.markdown(html, unsafe_allow_html=True)


# ---- Moving between the three pages ----
def go_auth(page_name):
    # page_name is "login", "signup" or "forgot".
    # We also clear old messages so they do not show up on the next page.
    st.session_state.auth_page = page_name
    st.session_state.login_error = ""
    st.session_state.su_error = ""
    st.session_state.su_done = False
    st.session_state.fp_error = ""
    st.session_state.fp_step = 1


def link_button(label, key, target_page):
    # A button that looks like a blue text link. The key must start with "link_"
    # because the CSS uses that to style it.
    st.button(label, key="link_" + key, on_click=go_auth, args=(target_page,))


# ---- Student / Supervisor switch ----
def set_value(state_key, value):
    st.session_state[state_key] = value


def role_toggle(state_key):
    # Two buttons side by side. The selected one is "primary" (blue).
    current = st.session_state.get(state_key, "Student")
    with st.container(key="role_toggle"):
        student_col, supervisor_col = st.columns(2)
        with student_col:
            st.button(
                "Student",
                key="role_student",
                type="primary" if current == "Student" else "secondary",
                on_click=set_value,
                args=(state_key, "Student"),
                use_container_width=True,
            )
        with supervisor_col:
            st.button(
                "Supervisor",
                key="role_supervisor",
                type="primary" if current == "Supervisor" else "secondary",
                on_click=set_value,
                args=(state_key, "Supervisor"),
                use_container_width=True,
            )


# ---- Checks used by more than one page ----
# Each check returns an error message, or an empty text when everything is fine.
def email_error(email):
    if not email:
        return "Enter your university email."
    if not re.fullmatch(r"[A-Za-z0-9._%+-]+@kust\.edu\.pk", email):
        return f"Use your university email ending with {ALLOWED_DOMAIN}"
    return ""


def password_error(password):
    if len(password) < 8:
        return "Password must be at least 8 characters."
    if not re.search(r"[A-Za-z]", password) or not re.search(r"[0-9]", password):
        return "Password must have at least one letter and one number."
    return ""
