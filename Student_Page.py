"""
Agentic FYP Progress Auditor - Student Dashboard
------------------------------------------------
Built with Streamlit (version 1.39 or newer).

How to run:
    streamlit run StudentDashboard.py

Note:
    All the numbers on this page are sample data for the design.
    Later, you can replace them with real data from your database.
"""

import streamlit as st


# ---------------------------------------------------------------------------
# Page settings (must be the first Streamlit command)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Student Dashboard | FYP Auditor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------------------------
# Sample data
# ---------------------------------------------------------------------------
STUDENT_LABEL = "Student (Group 3)"
PROJECT_PROGRESS = 62          # shown as a percentage
REPORTS_SUBMITTED = 4

# Each milestone has a title, a due date and a status.
# Status can be: "done", "progress" or "upcoming".
MILESTONES = [
    {"title": "Requirements and planning", "due": "Sep 20", "status": "done"},
    {"title": "UI and database design",    "due": "Oct 05", "status": "done"},
    {"title": "Authentication",            "due": "Oct 15", "status": "done"},
    {"title": "API integration",           "due": "Oct 30", "status": "progress"},
    {"title": "Progress reports module",   "due": "Nov 15", "status": "upcoming"},
    {"title": "AI audit",                  "due": "Dec 20", "status": "upcoming"},
    {"title": "Testing and demo",          "due": "Jan 25", "status": "upcoming"},
]

FEEDBACK = {
    "text": (
        "Good progress on authentication. Please add tests for the "
        "login endpoint before the next review."
    ),
    "author": "Supervisor",
    "when": "2 days ago",
}

REPO = {
    "name": "agentic-fyp-demo",
    "branch": "main",
    "commits_this_week": 14,
    "daily_commits": [3, 6, 2, 8, 4, 9, 5],   # one number for each day
    "last_commit": "Add login endpoint (2 days ago)",
}

# Each task has a text and a color for its small box.
PENDING_TASKS = [
    ("Write tests for login endpoint", "#ea580c"),
    ("Submit Progress Report 5",       "#2563eb"),
    ("Update README with setup steps", "#64748b"),
]

# Names shown in the left menu.
NAV_ITEMS = ["Dashboard", "My project", "Milestones", "Reports", "Repository", "Feedback"]

# How each milestone status looks: (badge text, css class)
STATUS_LOOK = {
    "done":     ("Done", "done"),
    "progress": ("In progress", "progress"),
    "upcoming": ("Upcoming", "upcoming"),
}


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------
# Streamlit reruns the file on every click, so we keep the
# selected menu item in session state.
if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


def go_to(page_name: str) -> None:
    """Remember which menu item the user clicked."""
    st.session_state.page = page_name


def log_out() -> None:
    """Demo log out. Later, clear the user session here."""
    st.toast("You are logged out (demo).")


# ---------------------------------------------------------------------------
# Small helpers that build HTML pieces
# ---------------------------------------------------------------------------
# Note: each helper returns one line of HTML without blank lines.
# Streamlit's markdown can break HTML that has blank lines inside it.

def stat_card(label: str, value: str, color: str) -> str:
    """One small card at the top (progress, milestones, deadline, reports)."""
    return (
        f'<div class="stat-card" style="border-left-color:{color}">'
        f'<div class="stat-label">{label}</div>'
        f'<div class="stat-value">{value}</div>'
        "</div>"
    )


def milestone_row(item: dict) -> str:
    """One row inside the Milestones card."""
    badge_text, css_class = STATUS_LOOK[item["status"]]
    # Only finished milestones get a check mark inside the circle.
    mark = "&#10003;" if item["status"] == "done" else ""
    return (
        '<div class="ms-row">'
        f'<div class="ms-icon {css_class}">{mark}</div>'
        '<div class="ms-text">'
        f'<div class="ms-title">{item["title"]}</div>'
        f'<div class="ms-due">Due {item["due"]}</div>'
        "</div>"
        f'<span class="badge {css_class}">{badge_text}</span>'
        "</div>"
    )


def milestones_card() -> str:
    rows = "".join(milestone_row(m) for m in MILESTONES)
    return f'<div class="card"><div class="card-title">Milestones</div>{rows}</div>'


def feedback_card() -> str:
    return (
        '<div class="card"><div class="card-title">Supervisor feedback</div>'
        '<div class="feedback-box">'
        f'<div class="feedback-text">{FEEDBACK["text"]}</div>'
        f'<div class="feedback-meta">{FEEDBACK["author"]} &nbsp;|&nbsp; {FEEDBACK["when"]}</div>'
        "</div></div>"
    )


def repo_card() -> str:
    # Turn each day's commit number into a bar height in pixels.
    counts = REPO["daily_commits"]
    bars = ""
    for index, count in enumerate(counts):
        is_last = index == len(counts) - 1
        color = "#7c3aed" if is_last else "#2563eb"   # last bar is purple
        bars += f'<span class="bar" style="height:{count * 10}px; background:{color}"></span>'

    return (
        '<div class="card"><div class="card-title">Repository</div>'
        f'<a class="repo-name" href="#">{REPO["name"]}</a>'
        f'<div class="repo-status">Connected &nbsp;|&nbsp; {REPO["branch"]} branch</div>'
        '<div class="commit-line">'
        f'<span class="commit-number">{REPO["commits_this_week"]}</span>'
        '<span class="commit-label">commits this week</span></div>'
        f'<div class="bars">{bars}</div>'
        f'<div class="last-commit">Last commit: {REPO["last_commit"]}</div>'
        "</div>"
    )


def tasks_card() -> str:
    items = "".join(
        f'<div class="task"><span class="task-box" style="border-color:{color}"></span>{text}</div>'
        for text, color in PENDING_TASKS
    )
    return f'<div class="card short"><div class="card-title">Pending tasks</div>{items}</div>'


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
.st-key-body {padding: 26px 36px 50px 36px;}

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
.card, .st-key-report_card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 24px;
}
.card.short, .st-key-report_card {min-height: 215px;}
.card-title {color: #0f172a; font-size: 19px; font-weight: 700; margin-bottom: 14px;}

/* ---- Milestones ---- */
.ms-row {
    display: flex; align-items: center; gap: 14px;
    padding: 11px 0;
    border-bottom: 1px solid #e2e8f0;
}
.ms-icon {
    width: 24px; height: 24px; border-radius: 50%;
    flex-shrink: 0;
    display: flex; align-items: center; justify-content: center;
    color: #ffffff; font-size: 14px; font-weight: 700;
}
.ms-icon.done {background: #16a34a;}
.ms-icon.progress {background: #2563eb;}
.ms-icon.upcoming {background: #64748b;}
.ms-text {flex: 1;}
.ms-title {color: #0f172a; font-size: 17px; font-weight: 600;}
.ms-due {color: #64748b; font-size: 13px;}
.badge {
    color: #ffffff; font-size: 13px; font-weight: 700;
    padding: 4px 14px; border-radius: 999px;
}
.badge.done {background: #16a34a;}
.badge.progress {background: #2563eb;}
.badge.upcoming {background: #64748b;}

/* ---- Supervisor feedback ---- */
.feedback-box {
    background: #f1f5f9;
    border-radius: 12px;
    padding: 18px 20px;
    min-height: 130px;
    display: flex; flex-direction: column; justify-content: space-between;
}
.feedback-text {color: #1e293b; font-size: 15px; line-height: 1.5;}
.feedback-meta {color: #64748b; font-size: 13px; margin-top: 22px;}

/* ---- Repository ---- */
.repo-name {color: #2563eb !important; font-size: 17px; font-weight: 700; text-decoration: none;}
.repo-status {color: #16a34a; font-size: 13px; margin: 2px 0 10px 0;}
.commit-line {display: flex; align-items: baseline; gap: 10px;}
.commit-number {color: #0f172a; font-size: 38px; font-weight: 700;}
.commit-label {color: #334155; font-size: 15px;}
.bars {display: flex; align-items: flex-end; gap: 9px; height: 96px; margin: 12px 0 8px 0;}
.bar {width: 22px; border-radius: 4px;}
.last-commit {color: #334155; font-size: 13px;}

/* ---- Pending tasks ---- */
.task {display: flex; align-items: center; gap: 14px; color: #1e293b; font-size: 16px; padding: 7px 0;}
.task-box {width: 22px; height: 22px; border: 3px solid #64748b; border-radius: 6px;}

/* ---- Submit progress report (file upload area) ---- */
[data-testid="stFileUploaderDropzone"] {
    border: 2px dashed #2563eb;
    border-radius: 14px;
    background: #ffffff;
}
[data-testid="stFileUploaderDropzone"] button {
    background: #2563eb; color: #ffffff; border: none; border-radius: 999px;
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
page_title = "Student Dashboard" if st.session_state.page == "Dashboard" else st.session_state.page

st.markdown(
    '<div class="topbar">'
    f'<div class="page-title">{page_title}</div>'
    f'<div class="user-pill"><span class="avatar">S</span>{STUDENT_LABEL}</div>'
    "</div>",
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Main content
# ---------------------------------------------------------------------------
with st.container(key="body"):

    # Only the Dashboard page is built for now.
    if st.session_state.page != "Dashboard":
        st.markdown(
            f'<div class="card"><div class="card-title">{st.session_state.page}</div>'
            '<div class="empty-note">This page is coming soon.</div></div>',
            unsafe_allow_html=True,
        )
        st.stop()

    # Numbers for the top cards are worked out from the data above.
    done_count = sum(1 for m in MILESTONES if m["status"] == "done")
    next_item = next((m for m in MILESTONES if m["status"] != "done"), None)
    next_deadline = next_item["due"] if next_item else "None"

    # --- Row 1: four small stat cards ---
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    c1.markdown(stat_card("Project progress", f"{PROJECT_PROGRESS}%", "#2563eb"), unsafe_allow_html=True)
    c2.markdown(stat_card("Milestones done", f"{done_count} / {len(MILESTONES)}", "#16a34a"), unsafe_allow_html=True)
    c3.markdown(stat_card("Next deadline", next_deadline, "#ea580c"), unsafe_allow_html=True)
    c4.markdown(stat_card("Reports submitted", str(REPORTS_SUBMITTED), "#7c3aed"), unsafe_allow_html=True)

    # --- Row 2: milestones on the left, feedback and repository on the right ---
    left, right = st.columns([1.55, 1], gap="medium")
    with left:
        st.markdown(milestones_card(), unsafe_allow_html=True)
    with right:
        st.markdown(feedback_card(), unsafe_allow_html=True)
        st.markdown(repo_card(), unsafe_allow_html=True)

    # --- Row 3: pending tasks on the left, report upload on the right ---
    left, right = st.columns([1.55, 1], gap="medium")
    with left:
        st.markdown(tasks_card(), unsafe_allow_html=True)
    with right:
        with st.container(key="report_card"):
            st.markdown('<div class="card-title">Submit progress report</div>', unsafe_allow_html=True)
            report_file = st.file_uploader(
                "Drop a PDF or DOCX here",
                type=["pdf", "docx"],
                label_visibility="collapsed",
                key="report_file",
            )
            if report_file is not None:
                st.success(f"Ready to submit: {report_file.name}")
                if st.button("Submit report", type="primary"):
                    # Later: save the file and update the database here.
                    st.toast("Report submitted (demo).")

st.markdown('<div class="sample-note">Sample data for design preview</div>', unsafe_allow_html=True)