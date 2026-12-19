# ---------------------------------------------------------------------------
# Student repository page
# ---------------------------------------------------------------------------
# Shows the GitHub repository of the student group and what the AI can see in it.
# For now the numbers are sample data (design demo).
# Later, read the real commits from the GitHub API inside shared/store.py.

import re

import streamlit as st

from shared import data, store
from shared.layout import stat_card
from shared.styles import BLUE, GREEN, ORANGE, PURPLE

# A GitHub link looks like: https://github.com/owner/repository
GITHUB_LINK = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?")


def connect_repo():
    # This runs when the "Connect repository" button is clicked.
    url = st.session_state.get("gh_url", "").strip()
    branch = st.session_state.get("gh_branch", "").strip()
    match = GITHUB_LINK.fullmatch(url)

    if not match:
        st.session_state.gh_error = "Enter a GitHub link like https://github.com/owner/repository"
        return
    if not branch or " " in branch:
        st.session_state.gh_error = "Enter a branch name without spaces, for example main."
        return

    # Everything is fine: save the new repository.
    repo = store.get_repo()
    repo["url"] = url
    repo["name"] = match.group(2)
    repo["branch"] = branch
    st.session_state.gh_error = ""
    st.session_state.gh_message = f"Connected to {repo['name']} ({branch} branch)."
    st.session_state.gh_url = ""


# ---- Small HTML helpers ----
def chart_card():
    # Turn each weekly number into a bar height in pixels.
    weekly = data.STUDENT_WEEKLY_COMMITS
    columns = ""
    for index, count in enumerate(weekly):
        color = PURPLE if index == len(weekly) - 1 else BLUE   # newest week is purple
        columns += (
            '<div class="week-col">'
            f'<div class="week-val">{count}</div>'
            f'<div class="week-bar" style="height:{count * 11}px; background:{color}"></div>'
            f'<div class="week-label">W{index + 1}</div>'
            "</div>"
        )
    return (
        '<div class="card h345"><div class="card-title">Commit activity (last 8 weeks)</div>'
        f'<div class="week-chart">{columns}</div></div>'
    )


def commits_card():
    rows = "".join(
        f'<div class="cm-row"><div class="cm-msg">{message}</div><div>{author}</div><div>{when}</div></div>'
        for message, author, when in data.RECENT_COMMITS
    )
    header = '<div class="cm-head"><div>Commit message</div><div>Author</div><div>When</div></div>'
    return f'<div class="card h345"><div class="card-title">Recent commits</div>{header}{rows}</div>'


def files_card():
    rows = ""
    for name, found, note in data.REPO_FILES:
        css_class = "done" if found else "upcoming"
        mark = "&#10003;" if found else "&ndash;"
        rows += (
            '<div class="file-row">'
            f'<div class="ms-icon {css_class}">{mark}</div>'
            f'<div><div class="file-name">{name}</div><div class="file-note">{note}</div></div>'
            "</div>"
        )
    return (
        '<div class="card h345"><div class="card-title">What the AI can see</div>'
        f"{rows}</div>"
    )


def render():
    st.session_state.setdefault("gh_error", "")
    st.session_state.setdefault("gh_message", "")

    repo = store.get_repo()
    stats = data.REPO_STATS

    # --- Row 1: four small stat cards ---
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    c1.markdown(stat_card("Commits this week", str(data.REPO["commits_this_week"]), BLUE), unsafe_allow_html=True)
    c2.markdown(stat_card("Total commits", str(stats["total_commits"]), GREEN), unsafe_allow_html=True)
    c3.markdown(stat_card("Contributors", str(stats["contributors"]), PURPLE), unsafe_allow_html=True)
    c4.markdown(stat_card("Last commit", stats["last_commit"], ORANGE), unsafe_allow_html=True)

    # --- Row 2: commit chart on the left, repository settings on the right ---
    left, right = st.columns([1.55, 1], gap="medium")
    left.markdown(chart_card(), unsafe_allow_html=True)

    with right:
        with st.container(key="connect_card"):
            st.markdown(
                '<div class="card-title">Connected repository</div>'
                f'<a class="repo-name" href="{repo["url"]}" target="_blank">{repo["name"]}</a>'
                f'<div class="repo-status">Connected &nbsp;|&nbsp; {repo["branch"]} branch</div>',
                unsafe_allow_html=True,
            )
            st.text_input("Change repository link", key="gh_url", placeholder="https://github.com/owner/repository")
            st.text_input("Branch", key="gh_branch", value=repo["branch"])
            st.button("Connect repository", key="pri_connect_repo", on_click=connect_repo)

            if st.session_state.gh_error:
                st.error(st.session_state.gh_error)
            if st.session_state.gh_message:
                st.success(st.session_state.gh_message)
                st.session_state.gh_message = ""
            st.markdown(
                '<div class="small-note">Demo: the numbers on this page are sample data '
                "until the GitHub connection is built.</div>",
                unsafe_allow_html=True,
            )

    # --- Row 3: recent commits on the left, files the AI found on the right ---
    left, right = st.columns([1.55, 1], gap="medium")
    left.markdown(commits_card(), unsafe_allow_html=True)
    right.markdown(files_card(), unsafe_allow_html=True)
