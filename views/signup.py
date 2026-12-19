# ---------------------------------------------------------------------------
# Create account page
# ---------------------------------------------------------------------------
# A student or a supervisor fills this form to make an account.
# The account is saved in the database (shared/db.py) with a hashed password.

import re

import streamlit as st

from shared import auth_ui, db


def create_account():
    # This runs when the "Create account" button is clicked.
    role = st.session_state.su_role
    name = st.session_state.get("su_name", "").strip()
    email = st.session_state.get("su_email", "").strip().lower()
    password = st.session_state.get("su_password", "")
    confirm = st.session_state.get("su_confirm", "")

    # Students give a registration number, supervisors give a department.
    if role == "Student":
        extra = st.session_state.get("su_reg", "").strip()
    else:
        extra = st.session_state.get("su_dept", "").strip()

    # Check the form from top to bottom and stop at the first problem.
    error = ""
    if len(name) < 3:
        error = "Enter your full name."
    elif auth_ui.email_error(email):
        error = auth_ui.email_error(email)
    elif role == "Student" and not re.fullmatch(r"[A-Za-z0-9]{6,20}", extra):
        error = "Enter a valid registration number (letters and numbers only)."
    elif role == "Supervisor" and len(extra) < 2:
        error = "Enter your department."
    elif auth_ui.password_error(password):
        error = auth_ui.password_error(password)
    elif password != confirm:
        error = "The two passwords do not match."

    if error:
        st.session_state.su_error = error
        return

    # Save the account. This fails if the email is already used.
    saved, message = db.create_user(role, name, email, password, extra)
    if not saved:
        st.session_state.su_error = message
        return

    # Everything is fine.
    st.session_state.su_error = ""
    st.session_state.su_done = True
    st.session_state.su_summary = {"name": name, "email": email, "role": role}
    # Help the user: the login page will show their email and a message.
    st.session_state.prefill_email = email
    st.session_state.login_role = role
    st.session_state.login_notice = "Account created. You can log in now."


def render():
    st.session_state.setdefault("su_role", "Student")
    st.session_state.setdefault("su_error", "")
    st.session_state.setdefault("su_done", False)

    left_col, right_col = st.columns(2)

    with left_col:
        auth_ui.show_left_panel()

    with right_col:
        with st.container(key="right_panel_form"):

            # ---- After the account is created ----
            if st.session_state.su_done:
                summary = st.session_state.su_summary
                st.markdown(
                    '<h2 class="welcome-title">All done</h2>'
                    '<div class="success-card">'
                    f'<div class="success-title">Welcome, {summary["name"]}</div>'
                    f'<div>Your {summary["role"].lower()} account for {summary["email"]} is ready.</div>'
                    '<div class="success-note">Your account is saved. '
                    "Log in with your email and password.</div>"
                    "</div>",
                    unsafe_allow_html=True,
                )
                auth_ui.link_button("Go to login", "login", "login")
                return

            # ---- The form ----
            st.markdown(
                '<h2 class="welcome-title">Create your account</h2>'
                '<p class="welcome-sub">Join the Agentic FYP Progress Auditor.</p>',
                unsafe_allow_html=True,
            )

            auth_ui.role_toggle("su_role")

            st.text_input("Full name", key="su_name", placeholder="Your full name")
            st.text_input("University email", key="su_email", placeholder="name@kust.edu.pk")

            if st.session_state.su_role == "Student":
                st.text_input("Registration number", key="su_reg", placeholder="For example SE120230000")
            else:
                st.text_input("Department", key="su_dept", placeholder="For example Institute of Computing")

            st.text_input("Password", key="su_password", type="password", placeholder="At least 8 characters")
            st.text_input("Confirm password", key="su_confirm", type="password", placeholder="Type the password again")

            st.button("Create account", key="action_signup", on_click=create_account, use_container_width=True)

            if st.session_state.su_error:
                st.error(st.session_state.su_error)

            auth_ui.link_button("Already have an account?  Log in", "login", "login")
