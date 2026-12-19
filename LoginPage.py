"""
#Agentic FYP Progress Auditor - Login Page
-----------------------------------------
#Built with Streamlit.

#How to run:
  #  pip install streamlit
  #  streamlit run login_page.py

#Logo:
    #Put your logo image in the same folder as this file and name it
    #"ioc_logo.png". The page will show it inside the white circle.
   # Until then, the circle shows a simple "Logo" placeholder.
"""

import base64
from pathlib import Path

import streamlit as st


# ---------------------------------------------------------------------------
# Basic page settings
# ---------------------------------------------------------------------------
# This must be the first Streamlit command in the file.
st.set_page_config(
    page_title="Login | FYP Progress Auditor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Name of the logo file. Change it here if your file has another name.
LOGO_FILE = Path(__file__).parent / "ioc_logo.png"

# The only email domain we allow for login.
ALLOWED_DOMAIN = "@kust.edu.pk"


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------
# Streamlit runs the whole script again on every click.
# Session state keeps values safe between these reruns.
if "role" not in st.session_state:
    st.session_state.role = "Student"   # Student is selected by default


def pick_role(role_name: str) -> None:
    """Save the role the user clicked on (Student or Supervisor)."""
    st.session_state.role = role_name


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------
def logo_html() -> str:
    """
   # Return the HTML for the round logo area.
   # If the logo file exists, show the image.
    #If not, show an empty circle with a small placeholder text.
    """
    if LOGO_FILE.exists():
        # Turn the image into text (base64) so we can put it inside HTML.
        encoded = base64.b64encode(LOGO_FILE.read_bytes()).decode()
        return (
            '<div class="logo-circle">'
            f'<img src="data:image/png;base64,{encoded}" alt="Institute of Computing logo">'
            "</div>"
        )

    # Placeholder circle - the logo will go here later.
    return '<div class="logo-circle"><span class="logo-hint">Logo</span></div>'


def check_login(email: str, password: str, role: str) -> tuple[bool, str]:
    """
    #Very simple checks for the login form.
   # This is only for the design demo - real login will use the database later.
   # It returns (True/False, message to show).
    """
    email = email.strip().lower()

    if not email or not password:
        return False, "Enter your email and password."

    if not email.endswith(ALLOWED_DOMAIN):
        return False, f"Use your university email ending with {ALLOWED_DOMAIN}"

    if len(password) < 6:
        return False, "Password must be at least 6 characters."

    return True, f"Logged in as {role}."


# ---------------------------------------------------------------------------
# Page styling (CSS)
# ---------------------------------------------------------------------------
# Streamlit has its own default look, so we change it with our own CSS.
# Colors used on this page:
#   dark navy  #0f172a  -> left panel
#   blue       #2563eb  -> main buttons and links
#   teal       #0d9488  -> GitHub tag
#   purple     #7c3aed  -> AI audit tag
#   orange     #ea580c, green #16a34a -> top color strip
PAGE_CSS = """
<style>
/* ---- Hide Streamlit's own menu, header and footer ---- */
#MainMenu, header, footer, [data-testid="stToolbar"] {visibility: hidden; height: 0;}

/* ---- Remove the default page padding so the panels touch the edges ---- */
.block-container {padding: 0 !important; max-width: 100% !important;}
[data-testid="stHorizontalBlock"] {gap: 0 !important;}
[data-testid="stColumn"], [data-testid="column"] {padding: 0 !important;}

html, body, [class*="css"] {font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;}

/* =================== LEFT PANEL =================== */
.left-panel {
    background: #0f172a;
    min-height: 100vh;
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 40px 24px;
}

/* The thin strip of five colors at the very top */
.color-strip {
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 12px;
    display: flex;
}
.color-strip div {flex: 1;}

/* White circle that holds the logo */
.logo-circle {
    width: 250px;
    height: 250px;
    border-radius: 50%;
    background: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    margin-bottom: 36px;
}
.logo-circle img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transform: scale(1.08);
}
.logo-hint {color: #94a3b8; font-size: 15px;}

.app-title {
    color: #ffffff;
    font-size: 38px;
    font-weight: 700;
    margin: 0 0 18px 0;
}
.app-tagline {
    color: #cbd5e1;
    font-size: 20px;
    line-height: 1.6;
    margin: 0 0 40px 0;
}

/* The three small colored tags */
.tag-row {display: flex; gap: 12px; justify-content: center; flex-wrap: wrap;}
.tag {
    color: #ffffff;
    font-size: 15px;
    font-weight: 600;
    padding: 8px 18px;
    border-radius: 999px;
}

.left-footer {
    position: absolute;
    bottom: 56px;
    color: #94a3b8;
    font-size: 14px;
}

/* =================== RIGHT PANEL =================== */
.st-key-right_panel {padding: 16vh 12% 40px 14%;}

.welcome-title {
    color: #1e293b;
    font-size: 40px;
    font-weight: 700;
    margin: 0 0 6px 0;
}
.welcome-sub {color: #475569; font-size: 18px; margin: 0 0 20px 0;}

/* Grey rounded box behind the Student / Supervisor buttons */
.st-key-role_toggle {
    background: #f1f5f9;
    border-radius: 999px;
    padding: 6px;
    margin-bottom: 4px;
}
.st-key-role_toggle [data-testid="stHorizontalBlock"] {gap: 0 !important;}

/* Both role buttons share this shape */
.st-key-role_toggle button {
    border-radius: 999px !important;
    border: none !important;
    height: 44px;
    width: 100%;
    font-weight: 600;
    font-size: 17px;
}

/* The selected role button is blue */
.st-key-role_toggle button[kind="primary"],
.st-key-role_toggle [data-testid="stBaseButton-primary"] {
    background: #2563eb !important;
    color: #ffffff !important;
}

/* The not-selected role button blends into the grey box */
.st-key-role_toggle button[kind="secondary"],
.st-key-role_toggle [data-testid="stBaseButton-secondary"] {
    background: transparent !important;
    color: #475569 !important;
}

/* Input labels (Email, Password) */
.stTextInput label p {color: #1e293b; font-weight: 600; font-size: 17px;}

/* Input boxes */
.stTextInput div[data-baseweb="input"] {
    border: 2px solid #cbd5e1 !important;
    border-radius: 8px !important;
    background: #ffffff !important;
    height: 58px;
}
.stTextInput div[data-baseweb="input"]:focus-within {border-color: #2563eb !important;}
.stTextInput input {font-size: 18px; padding-left: 18px; background: #ffffff;}

/* Big blue Log in button */
.st-key-login_btn {margin-top: 34px;}
.st-key-login_btn button {
    background: #2563eb !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    height: 66px;
    font-size: 20px !important;
    font-weight: 600;
}
.st-key-login_btn button:hover {background: #1d4ed8 !important;}

/* Links under the button */
.links-area {text-align: center; margin-top: 24px; font-size: 17px;}
.links-area a {color: #2563eb; text-decoration: none;}
.links-area p {color: #475569; margin-top: 14px;}
.links-area p a {color: #334155;}

/* Small note in the bottom right corner */
.sample-note {
    position: fixed;
    right: 48px;
    bottom: 16px;
    font-size: 12px;
    font-style: italic;
    color: #64748b;
}

/* On small screens the panels stack, so the left one should not fill the full height */
@media (max-width: 768px) {
    .left-panel {min-height: auto; padding: 60px 20px 90px;}
    .st-key-right_panel {padding: 40px 24px;}
    .app-title {font-size: 28px;}
}
</style>
"""

st.markdown(PAGE_CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Layout: two equal columns (left = branding, right = login form)
# ---------------------------------------------------------------------------
left_col, right_col = st.columns(2)


# ----------------------------- LEFT SIDE ----------------------------------
with left_col:
    # We build the whole left panel as one HTML block.
    # This gives us full control over colors and spacing.
    left_panel_html = f"""
    <div class="left-panel">
        <div class="color-strip">
            <div style="background:#2563eb"></div>
            <div style="background:#7c3aed"></div>
            <div style="background:#0d9488"></div>
            <div style="background:#ea580c"></div>
            <div style="background:#16a34a"></div>
        </div>

        {logo_html()}

        <h1 class="app-title">Agentic FYP Progress Auditor</h1>
        <p class="app-tagline">
            Evidence-based progress monitoring<br>for Final Year Projects
        </p>

        <div class="tag-row">
            <span class="tag" style="background:#2563eb">Reports</span>
            <span class="tag" style="background:#0d9488">GitHub evidence</span>
            <span class="tag" style="background:#7c3aed">AI audit</span>
        </div>

        <div class="left-footer">
            Kohat University of Science &amp; Technology &nbsp;|&nbsp; Institute of Computing
        </div>
    </div>
    """
    st.html(left_panel_html)


# ----------------------------- RIGHT SIDE ---------------------------------
with right_col:
    # The "key" gives this container a CSS class (st-key-right_panel),
    # so we can add padding to it from our CSS above.
    with st.container(key="right_panel"):

        st.markdown(
            '<h2 class="welcome-title">Welcome back</h2>'
            '<p class="welcome-sub">Log in to continue to your dashboard.</p>',
            unsafe_allow_html=True,
        )

        # --- Student / Supervisor switch ---
        # Two buttons side by side. The selected one is "primary" (blue),
        # the other one is "secondary" (plain).
        with st.container(key="role_toggle"):
            student_col, supervisor_col = st.columns(2)
            current_role = st.session_state.role

            with student_col:
                st.button(
                    "Student",
                    key="role_student",
                    type="primary" if current_role == "Student" else "secondary",
                    on_click=pick_role,
                    args=("Student",),
                    use_container_width=True,
                )
            with supervisor_col:
                st.button(
                    "Supervisor",
                    key="role_supervisor",
                    type="primary" if current_role == "Supervisor" else "secondary",
                    on_click=pick_role,
                    args=("Supervisor",),
                    use_container_width=True,
                )

        # --- Login form fields ---
        email = st.text_input("Email", placeholder="name@kust.edu.pk")
        password = st.text_input("Password", type="password", placeholder="••••••••")

        # --- Log in button ---
        if st.button("Log in", key="login_btn", use_container_width=True):
            ok, message = check_login(email, password, st.session_state.role)
            if ok:
                st.success(message)
                # Later: send the user to the Student or Supervisor dashboard here.
            else:
                st.error(message)

        # --- Forgot password and sign up links ---
        # "#" is a placeholder. Replace it with the real page links later.
        st.markdown(
            """
            <div class="links-area">
                <a href="#">Forgot password?</a>
                <p>New here?&nbsp; <a href="#">Create an account</a></p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Small note in the corner, same as the design
st.markdown('<div class="sample-note">Sample data for design preview</div>',
            unsafe_allow_html=True)