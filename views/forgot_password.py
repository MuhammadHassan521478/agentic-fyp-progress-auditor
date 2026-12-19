# ---------------------------------------------------------------------------
# Forgot password page
# ---------------------------------------------------------------------------
# Three steps:
#   1. The user types their university email.
#   2. The user types the reset code and a new password.
#   3. A message says the password was changed.
# The new password is saved in the database.
# No email is really sent yet, so the reset code is shown on screen (demo code).
# Later, send a real email with a random code.

import streamlit as st

from shared import auth_ui, data, db


def send_code():
    # Step 1 -> step 2
    email = st.session_state.get("fp_email_input", "").strip().lower()
    error = auth_ui.email_error(email)
    if not error and not db.email_exists(email):
        error = "No account is registered with this email."
    if error:
        st.session_state.fp_error = error
        return
    st.session_state.fp_error = ""
    st.session_state.fp_email = email
    st.session_state.fp_step = 2


def reset_password():
    # Step 2 -> step 3
    code = st.session_state.get("fp_code", "").strip()
    password = st.session_state.get("fp_password", "")
    confirm = st.session_state.get("fp_confirm", "")

    error = ""
    if code != data.DEMO_RESET_CODE:
        error = "The reset code is not correct."
    elif auth_ui.password_error(password):
        error = auth_ui.password_error(password)
    elif password != confirm:
        error = "The two passwords do not match."

    if error:
        st.session_state.fp_error = error
        return

    # Save the new password in the database.
    db.update_password(st.session_state.fp_email, password)

    st.session_state.fp_error = ""
    st.session_state.fp_step = 3
    # Help the user: the login page will show their email and a message.
    st.session_state.prefill_email = st.session_state.fp_email
    st.session_state.login_notice = "Password changed. Log in with your new password."


def use_other_email():
    # Go back to step 1.
    st.session_state.fp_error = ""
    st.session_state.fp_step = 1


def render():
    st.session_state.setdefault("fp_step", 1)
    st.session_state.setdefault("fp_error", "")
    st.session_state.setdefault("fp_email", "")

    left_col, right_col = st.columns(2)

    with left_col:
        auth_ui.show_left_panel()

    with right_col:
        with st.container(key="right_panel"):
            step = st.session_state.fp_step

            # ---- Step 3: done ----
            if step == 3:
                st.markdown(
                    '<h2 class="welcome-title">Password changed</h2>'
                    '<div class="success-card">'
                    '<div class="success-title">All set</div>'
                    "<div>You can now log in with your new password.</div>"
                    '<div class="success-note">Your password has been updated.</div>'
                    "</div>",
                    unsafe_allow_html=True,
                )
                auth_ui.link_button("Go to login", "login", "login")
                return

            # ---- Step 1: ask for the email ----
            if step == 1:
                st.markdown(
                    '<h2 class="welcome-title">Forgot your password?</h2>'
                    '<p class="welcome-sub">Enter your university email and we will send you a reset code.</p>',
                    unsafe_allow_html=True,
                )
                st.text_input("Email", key="fp_email_input", placeholder="name@kust.edu.pk")
                st.button("Send reset code", key="action_send_code", on_click=send_code, use_container_width=True)

            # ---- Step 2: code and new password ----
            else:
                st.markdown(
                    '<h2 class="welcome-title">Set a new password</h2>'
                    '<p class="welcome-sub">Check your email for the 6 digit code.</p>'
                    '<div class="info-box">'
                    f'We sent a code to {st.session_state.fp_email}.<br>'
                    f'Demo only: no email is sent, so use the code {data.DEMO_RESET_CODE}.'
                    "</div>",
                    unsafe_allow_html=True,
                )
                st.text_input("Reset code", key="fp_code", placeholder="6 digit code")
                st.text_input("New password", key="fp_password", type="password", placeholder="At least 8 characters")
                st.text_input("Confirm new password", key="fp_confirm", type="password", placeholder="Type the password again")
                st.button("Reset password", key="action_reset", on_click=reset_password, use_container_width=True)

            if st.session_state.fp_error:
                st.error(st.session_state.fp_error)

            if step == 2:
                st.button("Use a different email", key="link_other_email", on_click=use_other_email)
            auth_ui.link_button("Back to login", "back", "login")
