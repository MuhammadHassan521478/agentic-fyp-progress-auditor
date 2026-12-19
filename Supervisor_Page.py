"""
Agentic FYP Progress Auditor - Supervisor Dashboard
---------------------------------------------------
Built with Streamlit (version 1.39 or newer).

How to run:
    streamlit run Supervisor_Page.py

Note:
    All the numbers on this page are sample data for the design.
    Later, you can replace them with real data from your database.
"""

import streamlit as st


# ---------------------------------------------------------------------------
# Page settings (must be the first Streamlit command)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Supervisor Dashboard | FYP Auditor",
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
ORANGE = "#ea580c"
PURPLE = "#7c3aed"
SLATE = "#64748b"


# ---------------------------------------------------------------------------
# Sample data
# ---------------------------------------------------------------------------
SUPERVISOR_NAME = "Dr. Rabia Khan"

# Each group has a project name, progress (0-100), next milestone,
# last commit time and a status: "on_track", "check" or "overdue".
GROUPS = [
    {"name": "Group 1: Smart Attendance", "progress": 80, "next": "Testing",
     "last_commit": "1 day ago", "status": "on_track"},
    {"name": "Group 2: Crop Disease AI", "progress": 45, "next": "Model training",
     "last_commit": "12 days ago", "status": "check"},
    {"name": "Group 3: Hospital Portal", "progress": 62, "next": "API integration",
     "last_commit": "3 days ago", "status": "on_track"},
    {"name": "Group 4: Library System", "progress": 30, "next": "Database design",
     "last_commit": "9 days ago", "status": "overdue"},
    {"name": "Group 5: Chat Translator", "progress": 55, "next": "UI screens",
     "last_commit": "2 days ago", "status": "check"},
    {"name": "Group 6: Traffic Monitor", "progress": 74, "next": "Evaluation",
     "last_commit": "1 day ago", "status": "on_track"},
]

# For every status: badge text and the color used for the badge.
STATUS_LOOK = {
    "on_track": ("On track", GREEN),
    "check":    ("Check", AMBER),
    "overdue":  ("Overdue", ORANGE),
}

# Warning cards in the "Needs your attention" box: (title, message, color)
ALERTS = [
    ("Group 4", 'Milestone "Database design" is 5 days past its deadline.', ORANGE),
    ("Group 2", "No repository activity for 12 days.", AMBER),
    ("Group 5", 'Report says "login complete"; repository evidence is partial.', PURPLE),
]

# Number of commits in each of the last 8 weeks (all groups together).
WEEKLY_COMMITS = [12, 18, 9, 22, 15, 26, 19, 31]

# Results of the AI audit for all groups.
AUDIT_RESULTS = {"supported": 18, "partial": 7, "insufficient": 4}

# Names shown in the left menu.
NAV_ITEMS = ["Dashboard", "Groups", "Milestones", "Reports", "Audits", "Feedback"]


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
# Note: each helper returns HTML without blank lines.
# Streamlit's markdown can break HTML that has blank lines inside it.

def stat_card(label: str, value: str, color: str, extra: str = "") -> str:
    """One small card at the top. 'extra' is a small text on the right side."""
    extra_html = f'<div class="stat-extra">{extra}</div>' if extra else ""
    return (
        f'<div class="stat-card" style="border-left-color:{color}">'
        f'<div class="stat-label">{label}</div>'
        f'<div class="stat-value">{value}</div>'
        f"{extra_html}"
        "</div>"
    )


def group_row(group: dict) -> str:
    """One row of the student groups table."""
    badge_text, badge_color = STATUS_LOOK[group["status"]]
    # Groups that are on track get a blue bar, others use their status color.
    bar_color = BLUE if group["status"] == "on_track" else badge_color
    return (
        '<div class="t-row">'
        f'<div class="t-name">{group["name"]}</div>'
        '<div class="t-progress">'
        f'<div class="track"><div class="fill" style="width:{group["progress"]}%; background:{bar_color}"></div></div>'
        f'<span class="percent">{group["progress"]}%</span></div>'
        f'<div>{group["next"]}</div>'
        f'<div>{group["last_commit"]}</div>'
        f'<div><span class="badge" style="background:{badge_color}">{badge_text}</span></div>'
        "</div>"
    )


def groups_card() -> str:
    header = (
        '<div class="t-head"><div>Project</div><div>Progress</div>'
        "<div>Next milestone</div><div>Last commit</div><div>Status</div></div>"
    )
    rows = "".join(group_row(g) for g in GROUPS)
    return (
        '<div class="card tall"><div class="card-title">Student groups</div>'
        f"{header}{rows}</div>"
    )


def attention_card() -> str:
    items = "".join(
        f'<div class="alert" style="border-left-color:{color}">'
        f'<div class="alert-title" style="color:{color}">{title}</div>'
        f'<div class="alert-text">{message}</div></div>'
        for title, message, color in ALERTS
    )
    return f'<div class="card tall"><div class="card-title">Needs your attention</div>{items}</div>'


def commits_card() -> str:
    # Turn each weekly number into a bar height in pixels.
    columns = ""
    last_index = len(WEEKLY_COMMITS) - 1
    for index, count in enumerate(WEEKLY_COMMITS):
        color = PURPLE if index == last_index else BLUE   # newest week is purple
        columns += (
            '<div class="col">'
            f'<div class="val">{count}</div>'
            f'<div class="bar" style="height:{int(count * 5.3)}px; background:{color}"></div>'
            f'<div class="wk">W{index + 1}</div>'
            "</div>"
        )
    return (
        '<div class="card medium"><div class="card-title">Commits per week</div>'
        f'<div class="chart">{columns}</div></div>'
    )


def audit_card() -> str:
    supported = AUDIT_RESULTS["supported"]
    partial = AUDIT_RESULTS["partial"]
    insufficient = AUDIT_RESULTS["insufficient"]

    tiles = (
        f'<div class="tile" style="background:{GREEN}"><div class="tile-num">{supported}</div>Supported</div>'
        f'<div class="tile" style="background:{AMBER}"><div class="tile-num">{partial}</div>Partially supported</div>'
        f'<div class="tile" style="background:{SLATE}"><div class="tile-num">{insufficient}</div>Insufficient evidence</div>'
    )
    # The long bar is split by the size of each number (flex does the math).
    split_bar = (
        f'<span style="flex:{supported}; background:{GREEN}"></span>'
        f'<span style="flex:{partial}; background:{AMBER}"></span>'
        f'<span style="flex:{insufficient}; background:{SLATE}"></span>'
    )
    return (
        '<div class="card medium"><div class="card-title">Audit results (all groups)</div>'
        f'<div class="tiles">{tiles}</div>'
        f'<div class="split-bar">{split_bar}</div>'
        '<div class="audit-note">Insufficient evidence means the system could not confirm, '
        "not that work is missing.</div></div>"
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
.st-key-body {padding: 26px 36px 50px 36px;}

/* =================== SMALL STAT CARDS =================== */
.stat-card {
    position: relative;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-left: 8px solid #2563eb;
    border-radius: 14px;
    padding: 20px 22px;
    height: 100px;
}
.stat-label {color: #475569; font-size: 15px;}
.stat-value {color: #0f172a; font-size: 38px; font-weight: 700; line-height: 1.15;}
.stat-extra {position: absolute; right: 22px; bottom: 18px; color: #64748b; font-size: 13px;}

/* =================== BIG CARDS =================== */
.card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 24px;
}
.card.tall {min-height: 475px;}
.card.medium {min-height: 305px;}
.card-title {color: #0f172a; font-size: 19px; font-weight: 700; margin-bottom: 16px;}

/* ---- Student groups table ---- */
.t-head, .t-row {
    display: grid;
    grid-template-columns: 2.3fr 1.6fr 1.6fr 1.25fr 1fr;
    column-gap: 12px;
    align-items: center;
}
.t-head {
    color: #64748b; font-size: 14px; font-weight: 600;
    padding-bottom: 10px;
    border-bottom: 2px solid #e2e8f0;
}
.t-row {
    color: #1e293b; font-size: 15px;
    padding: 17px 0;
    border-bottom: 1px solid #e2e8f0;
}
.t-name {font-weight: 700;}
.t-progress {display: flex; align-items: center; gap: 10px;}
.track {width: 100px; height: 10px; border-radius: 999px; background: #e2e8f0; overflow: hidden;}
.fill {height: 100%; border-radius: 999px;}
.percent {color: #64748b; font-size: 13px;}
.badge {
    display: inline-block;
    color: #ffffff; font-size: 14px; font-weight: 700;
    padding: 5px 14px; border-radius: 999px;
}

/* ---- Needs your attention ---- */
.alert {
    background: #f1f5f9;
    border-left: 6px solid #ea580c;
    border-radius: 8px;
    padding: 14px 16px;
    min-height: 104px;
    margin-bottom: 16px;
}
.alert-title {font-size: 16px; font-weight: 700; margin-bottom: 4px;}
.alert-text {color: #1e293b; font-size: 14.5px; line-height: 1.45;}

/* ---- Commits per week chart ---- */
.chart {
    display: flex; align-items: flex-end; justify-content: space-around;
    height: 235px; padding-top: 6px;
}
.col {display: flex; flex-direction: column; align-items: center; justify-content: flex-end;}
.val {color: #0f172a; font-size: 13px; font-weight: 700; margin-bottom: 6px;}
.bar {width: 44px; border-radius: 6px 6px 0 0;}
.wk {color: #475569; font-size: 14px; margin-top: 10px;}

/* ---- Audit results ---- */
.tiles {display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px;}
.tile {
    color: #ffffff; font-size: 14px; font-weight: 700;
    text-align: center;
    border-radius: 14px;
    padding: 18px 8px;
    min-height: 98px;
}
.tile-num {font-size: 38px; font-weight: 700; line-height: 1.15;}
.split-bar {display: flex; height: 24px; margin: 34px 0 18px 0;}
.audit-note {color: #475569; font-size: 14px; font-style: italic;}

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
page_title = "Supervisor Dashboard" if st.session_state.page == "Dashboard" else st.session_state.page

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

    # Only the Dashboard page is built for now.
    if st.session_state.page != "Dashboard":
        st.markdown(
            f'<div class="card"><div class="card-title">{st.session_state.page}</div>'
            '<div class="empty-note">This page is coming soon.</div></div>',
            unsafe_allow_html=True,
        )
        st.stop()

    # Numbers for the top cards are worked out from the group data above.
    total_groups = len(GROUPS)
    on_track = sum(1 for g in GROUPS if g["status"] == "on_track")
    needs_attention = sum(1 for g in GROUPS if g["status"] == "check")
    overdue = sum(1 for g in GROUPS if g["status"] == "overdue")
    on_track_percent = round(on_track / total_groups * 100) if total_groups else 0

    # --- Row 1: four small stat cards ---
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    c1.markdown(stat_card("Student groups", str(total_groups), BLUE), unsafe_allow_html=True)
    c2.markdown(stat_card("On track", str(on_track), GREEN, f"{on_track_percent}%"), unsafe_allow_html=True)
    c3.markdown(stat_card("Needs attention", str(needs_attention), AMBER), unsafe_allow_html=True)
    c4.markdown(stat_card("Overdue milestones", str(overdue), ORANGE), unsafe_allow_html=True)

    # --- Row 2: groups table on the left, warnings on the right ---
    left, right = st.columns([2.05, 1], gap="medium")
    left.markdown(groups_card(), unsafe_allow_html=True)
    right.markdown(attention_card(), unsafe_allow_html=True)

    # --- Row 3: weekly commits on the left, audit results on the right ---
    left, right = st.columns(2, gap="medium")
    left.markdown(commits_card(), unsafe_allow_html=True)
    right.markdown(audit_card(), unsafe_allow_html=True)

st.markdown('<div class="sample-note">Sample data for design preview</div>', unsafe_allow_html=True)