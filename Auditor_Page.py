# ---------------------------------------------------------------------------
# Agentic FYP Progress Auditor - Audit Results Page
# ---------------------------------------------------------------------------
# Built with Streamlit (version 1.39 or newer).
#
# How to run:
#     python -m streamlit run Audit_Page.py
#
# Note:
#     All the data on this page is sample data for the design.
#     Later, the AI agent can fill the CLAIMS list with real results.
#
# Tip:
#     This file has only ONE block of triple quotes (the CSS block).
#     If you get a syntax error, check that block first.
# ---------------------------------------------------------------------------

import streamlit as st


# ---------------------------------------------------------------------------
# Page settings (must be the first Streamlit command)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Audit Results | FYP Auditor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------------------------
# Colors used on the page (kept in one place so they are easy to change)
# ---------------------------------------------------------------------------
BLUE = "#2563eb"
GREEN = "#16a34a"
AMBER = "#d97706"
PURPLE = "#7c3aed"
SLATE = "#64748b"


# ---------------------------------------------------------------------------
# Sample data
# ---------------------------------------------------------------------------
SUPERVISOR_NAME = "Dr. Rabia Khan"

# Which group and which report are being audited.
GROUP_NAME = "Group 3: Hospital Portal"
REPORT_NAME = "Progress Report 3 vs repository evidence"

# Each claim has: the sentence from the report, the audit result,
# and the evidence the AI found in the repository.
# Result can be: "supported", "partial" or "insufficient".
CLAIMS = [
    {"claim": "User authentication module completed", "result": "supported",
     "evidence": "login.py, auth_service.py, 6 commits, tests/test_auth.py"},
    {"claim": "Database design finalized", "result": "supported",
     "evidence": "models/ folder with 6 tables and a migration file"},
    {"claim": "Dashboard pages implemented", "result": "partial",
     "evidence": "dashboard.py found; charts not found yet"},
    {"claim": "ML model trained and evaluated", "result": "partial",
     "evidence": "train.py found; no evaluation results file"},
    {"claim": "Testing completed", "result": "insufficient",
     "evidence": "No test files found in the repository"},
]

# For every result: the badge text and the badge color.
RESULT_LOOK = {
    "supported":    ("Supported", GREEN),
    "partial":      ("Partially supported", AMBER),
    "insufficient": ("Insufficient evidence", SLATE),
}

NOTICE_TEXT = (
    "These are AI-assisted observations based on the report and repository. "
    "Insufficient evidence means the system could not confirm, "
    "not that work is missing."
)

# Names shown in the left menu.
NAV_ITEMS = ["Dashboard", "Groups", "Milestones", "Reports", "Audits", "Feedback"]


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------
# Streamlit reruns the file on every click, so we keep values in session state.
if "page" not in st.session_state:
    st.session_state.page = "Audits"     # this page opens first

if "saved_notes" not in st.session_state:
    st.session_state.saved_notes = []    # notes the supervisor saved

if "sent_notes" not in st.session_state:
    st.session_state.sent_notes = []     # notes sent to the group


# ---------------------------------------------------------------------------
# Button actions (these run when a button is clicked)
# ---------------------------------------------------------------------------
def go_to(page_name):
    # Remember which menu item the user clicked.
    st.session_state.page = page_name


def log_out():
    # Demo log out. Later, clear the user session here.
    st.toast("You are logged out (demo).")


def save_note():
    # Keep the comment for later, without sending it.
    text = st.session_state.get("note_text", "").strip()
    if not text:
        st.toast("Write a comment first.")
        return
    st.session_state.saved_notes.append(text)
    st.toast("Note saved (demo).")


def send_note():
    # Send the comment to the student group, then clear the box.
    text = st.session_state.get("note_text", "").strip()
    if not text:
        st.toast("Write a comment first.")
        return
    st.session_state.sent_notes.append(text)
    st.session_state.note_text = ""
    st.toast("Note sent to the group (demo).")


# ---------------------------------------------------------------------------
# Small helpers that build HTML pieces
# ---------------------------------------------------------------------------
# Each helper returns HTML without blank lines,
# because Streamlit's markdown can break HTML that has blank lines inside it.

def stat_card(label, value, color):
    # One small card at the top (claims found, supported, and so on).
    return (
        f'<div class="stat-card" style="border-left-color:{color}">'
        f'<div class="stat-label">{label}</div>'
        f'<div class="stat-value">{value}</div>'
        "</div>"
    )


def claim_row(item):
    # One row of the "Claims vs evidence" table.
    badge_text, badge_color = RESULT_LOOK[item["result"]]
    return (
        '<div class="c-row">'
        f'<div class="c-claim">{item["claim"]}</div>'
        f'<div><span class="badge" style="background:{badge_color}">{badge_text}</span></div>'
        f'<div class="c-evidence">{item["evidence"]}</div>'
        "</div>"
    )


def claims_card():
    header = (
        '<div class="c-head"><div>Claim from report</div>'
        "<div>Result</div><div>Evidence found in repository</div></div>"
    )
    rows = "".join(claim_row(item) for item in CLAIMS)
    return f'<div class="card"><div class="card-title">Claims vs evidence</div>{header}{rows}</div>'


def notice_card():
    return (
        '<div class="card short"><div class="card-title">Please note</div>'
        f'<div class="note-text">{NOTICE_TEXT}</div>'
        '<span class="judge-pill">Final judgement: supervisor</span>'
        "</div>"
    )


# ---------------------------------------------------------------------------
# Page styling (CSS)
# ---------------------------------------------------------------------------
PAGE_CSS = """
<style>
/* ---- Hide Streamlit's own menu, header and footer ---- */
#MainMenu, header, footer, [data-testid="stToolbar"] {visibility: hidden; height: 0;}

html, body, [class*="css"] {font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;}

/* ---- Page background and spacing ---- */
.stApp {background: #eef2f7;}
.block-container, [data-testid="stMainBlockContainer"] {
    padding: 0 !important;
    max-width: 100% !important;
}

/* =================== LEFT MENU (SIDEBAR) =================== */
[data-testid="stSidebar"] {
    background: #0f172a;
    min-width: 290px !important;
    max-width: 290px !important;
}
[data-testid="stSidebarHeader"], [data-testid="stSidebarCollapseButton"] {display: none;}
[data-testid="stSidebarUserContent"] {padding: 26px 18px;}

/* Logo circle and app name at the top of the menu */
.brand {display: flex; align-items: center; gap: 14px; margin: 0 0 34px 10px;}
.brand-logo {
    width: 46px; height: 46px; border-radius: 50%;
    background: #2563eb; color: #ffffff;
    display: flex; align-items: center; justify-content: center;
    font-size: 22px; font-weight: 700;
}
.brand-name {color: #ffffff; font-size: 20px; font-weight: 700; line-height: 1.2;}
.brand-sub {color: #94a3b8; font-size: 12px;}

/* Menu buttons: all look the same, the selected one is blue */
.st-key-sidebar_nav button {
    width: 100%;
    height: 52px;
    justify-content: flex-start;
    text-align: left;
    border: none !important;
    border-radius: 10px !important;
    padding-left: 18px;
}
.st-key-sidebar_nav button p {font-size: 17px; font-weight: 700;}
.st-key-sidebar_nav button[kind="secondary"],
.st-key-sidebar_nav [data-testid="stBaseButton-secondary"] {
    background: transparent !important;
    color: #cbd5e1 !important;
}
.st-key-sidebar_nav button[kind="secondary"]:hover {background: #1e293b !important;}
.st-key-sidebar_nav button[kind="primary"],
.st-key-sidebar_nav [data-testid="stBaseButton-primary"] {
    background: #2563eb !important;
    color: #ffffff !important;
}
/* The small round dot before each menu name */
.st-key-sidebar_nav button p::before {
    content: "";
    display: inline-block;
    width: 13px; height: 13px;
    border-radius: 50%;
    background: #64748b;
    margin-right: 20px;
    vertical-align: middle;
}
.st-key-sidebar_nav button[kind="primary"] p::before,
.st-key-sidebar_nav [data-testid="stBaseButton-primary"] p::before {background: #ffffff;}

/* Log out button stays at the bottom of the screen */
.st-key-logout {position: fixed; bottom: 22px; left: 18px; width: 254px;}
.st-key-logout button {
    background: transparent !important;
    border: none !important;
    color: #cbd5e1 !important;
    justify-content: flex-start;
    padding-left: 52px;
}

/* =================== TOP BAR =================== */
.topbar {
    background: #ffffff;
    border-bottom: 1px solid #e2e8f0;
    height: 86px;
    padding: 0 36px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.page-title {color: #0f172a; font-size: 28px; font-weight: 700;}
.user-pill {
    background: #f1f5f9;
    border-radius: 999px;
    padding: 8px 18px 8px 10px;
    display: flex; align-items: center; gap: 10px;
    color: #1e293b; font-weight: 600; font-size: 15px;
}
.avatar {
    width: 28px; height: 28px; border-radius: 50%;
    background: #7c3aed; color: #ffffff;
    display: flex; align-items: center; justify-content: center;
    font-size: 13px; font-weight: 700;
}

/* Space around all the content below the top bar */
.st-key-body {padding: 14px 36px 50px 36px;}

/* The line that says which group and report we are looking at */
.audit-subtitle {color: #0f172a; font-size: 19px; font-weight: 700; margin-bottom: 4px;}

/* =================== SMALL STAT CARDS =================== */
.stat-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-left: 8px solid #2563eb;
    border-radius: 14px;
    padding: 20px 22px;
    height: 100px;
}
.stat-label {color: #475569; font-size: 15px;}
.stat-value {color: #0f172a; font-size: 38px; font-weight: 700; line-height: 1.15;}

/* =================== BIG CARDS =================== */
.card, .st-key-notes_card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 24px;
}
.card.short, .st-key-notes_card {min-height: 240px;}
.card-title {color: #0f172a; font-size: 19px; font-weight: 700; margin-bottom: 16px;}

/* ---- Claims vs evidence table ---- */
.c-head, .c-row {
    display: grid;
    grid-template-columns: 1.9fr 1fr 3fr;
    column-gap: 14px;
    align-items: center;
}
.c-head {
    color: #64748b; font-size: 14px; font-weight: 700;
    padding-bottom: 10px;
    border-bottom: 2px solid #e2e8f0;
}
.c-row {padding: 26px 0; border-bottom: 1px solid #e2e8f0;}
.c-claim {color: #0f172a; font-size: 16px; font-weight: 700;}
.c-evidence {color: #1e293b; font-size: 15px;}
.badge {
    display: inline-block;
    color: #ffffff; font-size: 14px; font-weight: 700;
    padding: 5px 14px; border-radius: 999px;
}

/* ---- Supervisor notes (comment box and buttons) ---- */
.st-key-note_text [data-baseweb="textarea"],
.st-key-note_text [data-baseweb="base-input"] {
    background: #f1f5f9 !important;
    border: none !important;
    border-radius: 12px !important;
}
.st-key-note_text textarea {
    background: #f1f5f9 !important;
    font-size: 16px;
    padding: 18px 20px 60px 20px;
}
/* The two buttons sit on top of the bottom right corner of the comment box */
.st-key-note_buttons {margin-top: -64px; padding-right: 12px; position: relative; z-index: 5;}
.st-key-save_note button, .st-key-send_note button {
    height: 44px;
    border-radius: 999px !important;
    font-weight: 700;
}
.st-key-save_note button {
    background: #ffffff !important;
    color: #2563eb !important;
    border: 2px solid #2563eb !important;
}
.st-key-send_note button {
    background: #2563eb !important;
    color: #ffffff !important;
    border: none !important;
}

/* ---- Please note ---- */
.note-text {color: #1e293b; font-size: 15.5px; line-height: 1.6;}
.judge-pill {
    display: inline-block;
    background: #7c3aed; color: #ffffff;
    font-size: 15px; font-weight: 700;
    padding: 10px 22px; border-radius: 999px;
    margin-top: 32px;
}

/* ---- Coming soon box for pages we have not built yet ---- */
.empty-note {color: #475569; font-size: 16px;}

/* Small note in the bottom right corner */
.sample-note {
    position: fixed; right: 36px; bottom: 12px;
    font-size: 12px; font-style: italic; color: #64748b;
}
</style>
"""

st.markdown(PAGE_CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Left menu
# ---------------------------------------------------------------------------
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
        for name in NAV_ITEMS:
            st.button(
                name,
                key="nav_" + name.lower().replace(" ", "_"),
                type="primary" if st.session_state.page == name else "secondary",
                on_click=go_to,
                args=(name,),
            )

    with st.container(key="logout"):
        st.button("Log out", key="logout_btn", on_click=log_out)


# ---------------------------------------------------------------------------
# Top bar
# ---------------------------------------------------------------------------
page_title = "Audit Results" if st.session_state.page == "Audits" else st.session_state.page

st.markdown(
    '<div class="topbar">'
    f'<div class="page-title">{page_title}</div>'
    f'<div class="user-pill"><span class="avatar">{SUPERVISOR_NAME[0]}</span>{SUPERVISOR_NAME}</div>'
    "</div>",
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Main content
# ---------------------------------------------------------------------------
with st.container(key="body"):

    # Only the Audits page is built for now.
    if st.session_state.page != "Audits":
        st.markdown(
            f'<div class="card"><div class="card-title">{st.session_state.page}</div>'
            '<div class="empty-note">This page is coming soon.</div></div>',
            unsafe_allow_html=True,
        )
        st.stop()

    # Which group and report are we looking at?
    st.markdown(
        f'<div class="audit-subtitle">{GROUP_NAME} &nbsp;|&nbsp; {REPORT_NAME}</div>',
        unsafe_allow_html=True,
    )

    # The numbers for the top cards are counted from the CLAIMS list.
    total_claims = len(CLAIMS)
    supported = sum(1 for c in CLAIMS if c["result"] == "supported")
    partial = sum(1 for c in CLAIMS if c["result"] == "partial")
    insufficient = sum(1 for c in CLAIMS if c["result"] == "insufficient")

    # --- Row 1: four small stat cards ---
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    c1.markdown(stat_card("Claims found", str(total_claims), BLUE), unsafe_allow_html=True)
    c2.markdown(stat_card("Supported", str(supported), GREEN), unsafe_allow_html=True)
    c3.markdown(stat_card("Partially supported", str(partial), AMBER), unsafe_allow_html=True)
    c4.markdown(stat_card("Insufficient evidence", str(insufficient), SLATE), unsafe_allow_html=True)

    # --- Row 2: the claims table ---
    st.markdown(claims_card(), unsafe_allow_html=True)

    # --- Row 3: supervisor notes on the left, notice on the right ---
    left, right = st.columns([1.5, 1], gap="medium")

    with left:
        with st.container(key="notes_card"):
            st.markdown('<div class="card-title">Supervisor notes</div>', unsafe_allow_html=True)
            st.text_area(
                "Comment",
                key="note_text",
                placeholder="Add your comment for the group...",
                height=130,
                label_visibility="collapsed",
            )
            with st.container(key="note_buttons"):
                _space, save_col, send_col = st.columns([6, 1.5, 1.3])
                save_col.button("Save note", key="save_note", on_click=save_note, use_container_width=True)
                send_col.button("Send", key="send_note", on_click=send_note, use_container_width=True)

    with right:
        st.markdown(notice_card(), unsafe_allow_html=True)

st.markdown('<div class="sample-note">Sample data for design preview</div>', unsafe_allow_html=True)