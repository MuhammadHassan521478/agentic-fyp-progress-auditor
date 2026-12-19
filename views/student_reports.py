# ---------------------------------------------------------------------------
# Student reports page
# ---------------------------------------------------------------------------
# The student uploads a progress report here and sees the history of all reports.
# The file is saved in the "uploads" folder and its details in the database.

import streamlit as st

from shared import data, store
from shared.layout import stat_card
from shared.styles import BLUE, GREEN, ORANGE, PURPLE

MAX_FILE_MB = 10


def submit_report():
    # This runs when the "Submit report" button is clicked.
    title = st.session_state.get("rp_title", "").strip()
    uploaded = st.session_state.get(f"rp_file_{st.session_state.upload_round}")

    # Check the form and stop at the first problem.
    if not title:
        st.session_state.rp_error = "Give the report a title."
        return
    if uploaded is None:
        st.session_state.rp_error = "Choose a PDF or DOCX file."
        return
    if uploaded.size > MAX_FILE_MB * 1024 * 1024:
        st.session_state.rp_error = f"The file is too big. The limit is {MAX_FILE_MB} MB."
        return

    # Everything is fine: save the file and the report details.
    note = st.session_state.get("rp_note", "").strip()
    store.add_report(st.session_state.user["id"], title, uploaded.name, uploaded.getvalue(), note)

    # Clear the form. A new upload round gives the file box a new key, which empties it.
    st.session_state.upload_round += 1
    st.session_state.rp_title = ""
    st.session_state.rp_note = ""
    st.session_state.rp_error = ""
    st.session_state.rp_message = f"{title} was submitted. The AI audit will start soon."


# ---- Small HTML helpers ----
# They return HTML without empty lines,
# because Streamlit's markdown can break HTML that has empty lines inside it.
def report_row(report):
    badge_text, badge_color = data.REPORT_STATUS_LOOK[report["status"]]
    return (
        '<div class="h-row">'
        f'<div class="h-title">{report["title"]}</div>'
        f'<div>{report["submitted"]}</div>'
        f'<div>{report["file"]}<div class="h-sub">{report["size"]}</div></div>'
        f'<div><span class="badge" style="background:{badge_color}">{badge_text}</span>'
        f'<div class="h-sub">{report["summary"]}</div></div>'
        "</div>"
    )


def history_card(reports):
    header = (
        '<div class="h-head"><div>Report</div><div>Submitted</div>'
        "<div>File</div><div>Audit result</div></div>"
    )
    # Newest report first.
    rows = "".join(report_row(r) for r in reversed(reports))
    if not rows:
        rows = '<div class="h-row"><div class="h-sub">No reports yet. Submit your first report above.</div></div>'
    return f'<div class="card"><div class="card-title">Report history</div>{header}{rows}</div>'


def tips_card():
    items = "".join(
        f'<div class="tip-row"><span class="tip-dot"></span>{tip}</div>' for tip in data.REPORT_TIPS
    )
    return (
        '<div class="card h440"><div class="card-title">Before you submit</div>'
        f"{items}"
        '<div class="tip-note">The AI agent compares the claims in your report '
        "with the commits, files and tests in your repository.</div></div>"
    )


def render():
    st.session_state.setdefault("upload_round", 0)
    st.session_state.setdefault("rp_error", "")
    st.session_state.setdefault("rp_message", "")

    reports = store.get_reports(st.session_state.user["id"])
    audited = sum(1 for r in reports if r["status"] != "pending")
    waiting = len(reports) - audited

    # --- Row 1: four small stat cards ---
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    c1.markdown(stat_card("Reports submitted", str(len(reports)), BLUE), unsafe_allow_html=True)
    c2.markdown(stat_card("Audited", str(audited), GREEN), unsafe_allow_html=True)
    c3.markdown(stat_card("Awaiting audit", str(waiting), PURPLE), unsafe_allow_html=True)
    c4.markdown(stat_card("Next report due", data.NEXT_REPORT_DUE, ORANGE), unsafe_allow_html=True)

    # --- Row 2: upload form on the left, advice on the right ---
    left, right = st.columns([1.55, 1], gap="medium")
    with left:
        with st.container(key="upload_card"):
            st.markdown('<div class="card-title">Submit a progress report</div>', unsafe_allow_html=True)
            st.text_input("Report title", key="rp_title", placeholder="For example: Progress Report 5")
            st.file_uploader(
                "Report file (PDF or DOCX)",
                type=["pdf", "docx"],
                key=f"rp_file_{st.session_state.upload_round}",
            )
            st.text_area(
                "Note for your supervisor (optional)",
                key="rp_note",
                height=90,
                placeholder="Anything your supervisor should know about this report...",
            )
            st.button("Submit report", key="pri_submit_report", on_click=submit_report)

            if st.session_state.rp_error:
                st.error(st.session_state.rp_error)
            if st.session_state.rp_message:
                st.success(st.session_state.rp_message)
                st.session_state.rp_message = ""
    with right:
        st.markdown(tips_card(), unsafe_allow_html=True)

    # --- Row 3: report history ---
    st.markdown(history_card(reports), unsafe_allow_html=True)
