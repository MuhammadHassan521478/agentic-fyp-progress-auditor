# ---------------------------------------------------------------------------
# Supervisor dashboard page
# ---------------------------------------------------------------------------

import streamlit as st

from shared import data
from shared.layout import stat_card
from shared.styles import AMBER, BLUE, GREEN, ORANGE, PURPLE, SLATE


def group_row(group):
    # One row of the student groups table.
    badge_text, badge_color = data.GROUP_STATUS_LOOK[group["status"]]
    # Groups that are on track get a blue bar, others use their status color.
    bar_color = BLUE if group["status"] == "on_track" else badge_color
    return (
        '<div class="t-row">'
        f'<div class="t-name">{group["name"]}</div>'
        '<div class="p-wrap">'
        f'<div class="p-track"><div class="p-fill" style="width:{group["progress"]}%; background:{bar_color}"></div></div>'
        f'<span class="p-percent">{group["progress"]}%</span></div>'
        f'<div>{group["next"]}</div>'
        f'<div>{group["last_commit"]}</div>'
        f'<div><span class="badge" style="background:{badge_color}">{badge_text}</span></div>'
        "</div>"
    )


def groups_card():
    header = (
        '<div class="t-head"><div>Project</div><div>Progress</div>'
        "<div>Next milestone</div><div>Last commit</div><div>Status</div></div>"
    )
    rows = "".join(group_row(g) for g in data.GROUPS)
    return f'<div class="card tall"><div class="card-title">Student groups</div>{header}{rows}</div>'


def attention_card():
    items = "".join(
        f'<div class="warn-box" style="border-left-color:{color}">'
        f'<div class="warn-title" style="color:{color}">{title}</div>'
        f'<div class="warn-text">{message}</div></div>'
        for title, message, color in data.ALERTS
    )
    return f'<div class="card tall"><div class="card-title">Needs your attention</div>{items}</div>'


def commits_card():
    # Turn each weekly number into a bar height in pixels.
    weekly = data.WEEKLY_COMMITS
    columns = ""
    for index, count in enumerate(weekly):
        color = PURPLE if index == len(weekly) - 1 else BLUE   # newest week is purple
        columns += (
            '<div class="week-col">'
            f'<div class="week-val">{count}</div>'
            f'<div class="week-bar" style="height:{int(count * 5.3)}px; background:{color}"></div>'
            f'<div class="week-label">W{index + 1}</div>'
            "</div>"
        )
    return (
        '<div class="card medium"><div class="card-title">Commits per week</div>'
        f'<div class="week-chart">{columns}</div></div>'
    )


def audit_card():
    results = data.AUDIT_RESULTS
    supported = results["supported"]
    partial = results["partial"]
    insufficient = results["insufficient"]

    tiles = (
        f'<div class="audit-tile" style="background:{GREEN}"><div class="audit-tile-num">{supported}</div>Supported</div>'
        f'<div class="audit-tile" style="background:{AMBER}"><div class="audit-tile-num">{partial}</div>Partially supported</div>'
        f'<div class="audit-tile" style="background:{SLATE}"><div class="audit-tile-num">{insufficient}</div>Insufficient evidence</div>'
    )
    # The long bar is split by the size of each number (flex does the math).
    split_bar = (
        f'<span style="flex:{supported}; background:{GREEN}"></span>'
        f'<span style="flex:{partial}; background:{AMBER}"></span>'
        f'<span style="flex:{insufficient}; background:{SLATE}"></span>'
    )
    return (
        '<div class="card medium"><div class="card-title">Audit results (all groups)</div>'
        f'<div class="audit-tiles">{tiles}</div>'
        f'<div class="split-bar">{split_bar}</div>'
        '<div class="audit-note">Insufficient evidence means the system could not confirm, '
        "not that work is missing.</div></div>"
    )


def render():
    # Numbers for the top cards are worked out from the group data.
    groups = data.GROUPS
    total_groups = len(groups)
    on_track = sum(1 for g in groups if g["status"] == "on_track")
    needs_attention = sum(1 for g in groups if g["status"] == "check")
    overdue = sum(1 for g in groups if g["status"] == "overdue")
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
