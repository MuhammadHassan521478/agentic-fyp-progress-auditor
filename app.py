# ---------------------------------------------------------------------------
# Agentic FYP Progress Auditor - main app
# ---------------------------------------------------------------------------
# This is the file you run. It decides what to show:
#   - no user logged in  ->  login, create account or forgot password page
#   - student logged in  ->  student menu and pages
#   - supervisor         ->  supervisor menu and pages
#
# How to run:
#     python -m streamlit run app.py

import streamlit as st

from shared import data, db
from shared.layout import coming_soon, render_sidebar, render_topbar
from shared.styles import inject_css
from views import (audit_results, forgot_password, login, signup,
                   student_dashboard, student_reports, student_repository,
                   supervisor_dashboard)

# Page settings (must be the first Streamlit command)
st.set_page_config(
    page_title="FYP Progress Auditor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Session state keeps values between clicks (Streamlit reruns this file on every click).
st.session_state.setdefault("user", None)       # None means nobody is logged in
st.session_state.setdefault("page", "Dashboard")
st.session_state.setdefault("auth_page", "login")  # login, signup or forgot

# Create the database tables (and the demo accounts) if they are not there yet.
db.init_db()

# Which function draws which page, for each role.
# Menu items that are not listed here show the "coming soon" box.
PAGES = {
    "student": {
        "Dashboard": student_dashboard.render,
        "Reports": student_reports.render,
        "Repository": student_repository.render,
    },
    "supervisor": {
        "Dashboard": supervisor_dashboard.render,
        "Audits": audit_results.render,
    },
}


def show_login():
    # Three pages share the same look: login, create account and forgot password.
    inject_css("base", "login")
    auth_page = st.session_state.auth_page
    if auth_page == "signup":
        signup.render()
    elif auth_page == "forgot":
        forgot_password.render()
    else:
        login.render()
    st.markdown('<div class="sample-note">Sample data for design preview</div>', unsafe_allow_html=True)


def show_app():
    user = st.session_state.user
    role = user["role"]
    page = st.session_state.page

    inject_css("base", "app")
    render_sidebar(data.NAV_ITEMS[role])
    render_topbar(data.PAGE_TITLES.get((role, page), page), user["display_name"])

    with st.container(key="body"):
        draw_page = PAGES[role].get(page)
        if draw_page is not None:
            draw_page()
        else:
            coming_soon(page)

    st.markdown('<div class="sample-note">Sample data for design preview</div>', unsafe_allow_html=True)


if st.session_state.user is None:
    show_login()
else:
    show_app()
