# ---------------------------------------------------------------------------
# Login page
# ---------------------------------------------------------------------------
# Shows the branding on the left and the login form on the right.
# After a good login, the user goes to the Student or Supervisor dashboard.

import streamlit as st

from shared import auth_ui, db


def attempt_login():
    # Check the email and password against the database.
    email = st.session_state.get("login_email", "").strip().lower()
    password = st.session_state.get("login_password", "")
    role = st.session_state.login_role

    if not email or not password:
        st.session_state.login_error = "Enter your email and password."
        return

    account = db.authenticate(email, password)
    if account is None:
        st.session_state.login_error = "Wrong email or password."
    elif account["role"] != role.lower():
        # The password is right, but the user picked the wrong role button.
        right_role = account["role"].capitalize()
        st.session_state.login_error = f"This is a {account['role']} account. Choose {right_role} above."
    else:
        # Login is good: save who the user is and open the first page.
        st.session_state.user = {
            "id": account["id"],
            "role": account["role"],
            "email": account["email"],
            "display_name": account["full_name"],
        }
        st.session_state.page = "Dashboard"
        st.session_state.login_error = ""
        st.session_state.login_password = ""


def render():
    st.session_state.setdefault("login_role", "Student")
    st.session_state.setdefault("login_error", "")

    left_col, right_col = st.columns(2)

    with left_col:
        auth_ui.show_left_panel()

    with right_col:
        with st.container(key="right_panel"):
            st.markdown(
                '<h2 class="welcome-title">Welcome back</h2>'
                '<p class="welcome-sub">Log in to continue to your dashboard.</p>',
                unsafe_allow_html=True,
            )

            # A message from another page (for example "Account created").
            notice = st.session_state.pop("login_notice", "")
            if notice:
                st.success(notice)

            auth_ui.role_toggle("login_role")

            # "prefill_email" is set after creating an account or resetting a password.
            st.text_input(
                "Email",
                key="login_email",
                value=st.session_state.pop("prefill_email", ""),
                placeholder="name@kust.edu.pk",
            )
            st.text_input("Password", key="login_password", type="password", placeholder="••••••••")

            st.button("Log in", key="action_login", on_click=attempt_login, use_container_width=True)

            # Show the error message from the last login try (if there is one).
            if st.session_state.login_error:
                st.error(st.session_state.login_error)

            auth_ui.link_button("Forgot password?", "forgot", "forgot")
            auth_ui.link_button("New here?  Create an account", "signup", "signup")

            # Demo accounts, so the supervisor and the panel can try the app quickly.
            # Remove this box before the final submission.
            st.markdown(
                '<div class="demo-hint"><b>Demo accounts</b><br>'
                "Student: student@kust.edu.pk / Student123<br>"
                "Supervisor: supervisor@kust.edu.pk / Supervisor123</div>",
                unsafe_allow_html=True,
            )
