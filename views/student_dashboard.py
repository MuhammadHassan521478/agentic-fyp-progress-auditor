# ---------------------------------------------------------------------------
# Student dashboard page
# ---------------------------------------------------------------------------

import streamlit as st

from shared import data, store
from shared.layout import stat_card
from shared.styles import BLUE, GREEN, ORANGE, PURPLE

# How each milestone status looks: (badge text, css class)
STATUS_LOOK = {
    "done":     ("Done", "done"),
    "progress": ("In progress", "progress"),
    "upcoming": ("Upcoming", "upcoming"),
}


def milestone_row(item):
    # One row inside the Milestones card.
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


def milestones_card():
    rows = "".join(milestone_row(m) for m in data.MILESTONES)
    return f'<div class="card"><div class="card-title">Milestones</div>{rows}</div>'


def feedback_card():
    feedback = data.FEEDBACK
    return (
        '<div class="card"><div class="card-title">Supervisor feedback</div>'
        '<div class="feedback-box">'
        f'<div class="feedback-text">{feedback["text"]}</div>'
        f'<div class="feedback-meta">{feedback["author"]} &nbsp;|&nbsp; {feedback["when"]}</div>'
        "</div></div>"
    )


def repo_card():
    # The repository name, link and branch come from the store (they can be changed on the Repository page).
    repo = dict(data.REPO)
    repo.update(store.get_repo())
    # Turn each day's commit number into a bar height in pixels.
    counts = repo["daily_commits"]
    bars = ""
    for index, count in enumerate(counts):
        is_last = index == len(counts) - 1
        color = PURPLE if is_last else BLUE   # the last bar is purple
        bars += f'<span class="repo-bar" style="height:{count * 10}px; background:{color}"></span>'

    return (
        '<div class="card"><div class="card-title">Repository</div>'
        f'<a class="repo-name" href="{repo["url"]}" target="_blank">{repo["name"]}</a>'
        f'<div class="repo-status">Connected &nbsp;|&nbsp; {repo["branch"]} branch</div>'
        '<div class="commit-line">'
        f'<span class="commit-number">{repo["commits_this_week"]}</span>'
        '<span class="commit-label">commits this week</span></div>'
        f'<div class="repo-bars">{bars}</div>'
        f'<div class="last-commit">Last commit: {repo["last_commit"]}</div>'
        "</div>"
    )


def tasks_card():
    items = "".join(
        f'<div class="task"><span class="task-box" style="border-color:{color}"></span>{text}</div>'
        for text, color in data.PENDING_TASKS
    )
    return f'<div class="card tasks"><div class="card-title">Pending tasks</div>{items}</div>'


def render():
    # Numbers for the top cards are worked out from the data.
    milestones = data.MILESTONES
    done_count = sum(1 for m in milestones if m["status"] == "done")
    next_item = next((m for m in milestones if m["status"] != "done"), None)
    next_deadline = next_item["due"] if next_item else "None"

    # --- Row 1: four small stat cards ---
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    c1.markdown(stat_card("Project progress", f"{data.PROJECT_PROGRESS}%", BLUE), unsafe_allow_html=True)
    c2.markdown(stat_card("Milestones done", f"{done_count} / {len(milestones)}", GREEN), unsafe_allow_html=True)
    c3.markdown(stat_card("Next deadline", next_deadline, ORANGE), unsafe_allow_html=True)
    c4.markdown(stat_card("Reports submitted", str(len(store.get_reports(st.session_state.user["id"]))), PURPLE), unsafe_allow_html=True)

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
