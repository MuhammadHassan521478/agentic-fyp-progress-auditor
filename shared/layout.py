# ---------------------------------------------------------------------------
# Shared layout pieces: left menu, top bar, stat card, coming soon box
# ---------------------------------------------------------------------------
# Every dashboard page uses these, so they are written only once.

import streamlit as st


# ---- Button actions (these run when a button is clicked) ----
def go_to(page_name):
    # Remember which menu item the user clicked.
    st.session_state.page = page_name


def log_out():
    # Forget the user and go back to the login page.
    st.session_state.user = None
    st.session_state.page = "Dashboard"
    st.session_state.auth_page = "login"
    st.session_state.login_error = ""


# ---- Small HTML helpers ----
# They return HTML without empty lines,
# because Streamlit's markdown can break HTML that has empty lines inside it.
def stat_card(label, value, color, extra=""):
    # One small card at the top of a page. 'extra' is a small text on the right.
    extra_html = f'<div class="stat-extra">{extra}</div>' if extra else ""
    return (
        f'<div class="stat-card" style="border-left-color:{color}">'
        f'<div class="stat-label">{label}</div>'
        f'<div class="stat-value">{value}</div>'
        f"{extra_html}"
        "</div>"
    )


def coming_soon(page_name):
    # A simple box for pages that are not built yet.
    st.markdown(
        f'<div class="card"><div class="card-title">{page_name}</div>'
        '<div class="empty-note">This page is coming soon.</div></div>',
        unsafe_allow_html=True,
    )


# ---- Left menu ----
def render_sidebar(nav_items):
    with st.sidebar:
        st.markdown(
            '<div class="brand">'
            '<div class="brand-logo">F</div>'
            '<div><div class="brand-name">FYP Auditor</div>'
            '<div class="brand-sub">Progress &amp; evidence</div></div>'
            "</div>",
            unsafe_allow_html=True,
        )

        # The key gives this container a CSS class (st-key-sidebar_nav).
        with st.container(key="sidebar_nav"):
            for name in nav_items:
                st.button(
                    name,
                    key="nav_" + name.lower().replace(" ", "_"),
                    type="primary" if st.session_state.page == name else "secondary",
                    on_click=go_to,
                    args=(name,),
                )

        with st.container(key="logout"):
            st.button("Log out", key="logout_btn", on_click=log_out)


# ---- Top bar ----
def render_topbar(title, user_name):
    st.markdown(
        '<div class="topbar">'
        f'<div class="page-title">{title}</div>'
        f'<div class="user-pill"><span class="avatar">{user_name[0]}</span>{user_name}</div>'
        "</div>",
        unsafe_allow_html=True,
    )
