# ---------------------------------------------------------------------------
# Audit results page (supervisor)
# ---------------------------------------------------------------------------
# Compares what the report claims with the evidence found in the repository.

import streamlit as st

from shared import data
from shared.layout import stat_card
from shared.styles import AMBER, BLUE, GREEN, SLATE


# ---- Button actions (these run when a button is clicked) ----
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


# ---- Small HTML helpers ----
def claim_row(item):
    # One row of the "Claims vs evidence" table.
    badge_text, badge_color = data.RESULT_LOOK[item["result"]]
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
    rows = "".join(claim_row(item) for item in data.CLAIMS)
    return f'<div class="card"><div class="card-title">Claims vs evidence</div>{header}{rows}</div>'


def notice_card():
    return (
        '<div class="card notice"><div class="card-title">Please note</div>'
        f'<div class="note-text">{data.NOTICE_TEXT}</div>'
        '<span class="judge-pill">Final judgement: supervisor</span>'
        "</div>"
    )


def render():
    # Lists that keep the supervisor's notes while the app is open.
    st.session_state.setdefault("saved_notes", [])
    st.session_state.setdefault("sent_notes", [])

    # Which group and report are we looking at?
    st.markdown(
        f'<div class="audit-subtitle">{data.AUDIT_GROUP_NAME} &nbsp;|&nbsp; {data.AUDIT_REPORT_NAME}</div>',
        unsafe_allow_html=True,
    )

    # The numbers for the top cards are counted from the claims list.
    claims = data.CLAIMS
    supported = sum(1 for c in claims if c["result"] == "supported")
    partial = sum(1 for c in claims if c["result"] == "partial")
    insufficient = sum(1 for c in claims if c["result"] == "insufficient")

    # --- Row 1: four small stat cards ---
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    c1.markdown(stat_card("Claims found", str(len(claims)), BLUE), unsafe_allow_html=True)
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
