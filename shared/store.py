# ---------------------------------------------------------------------------
# Data the pages read and write
# ---------------------------------------------------------------------------
# Reports now come from the database (shared/db.py).
# The repository details are still kept in the session (they are lost on refresh).
# Later, move the repository into the database too.
# The pages will not need any change, because they only call these functions.

import streamlit as st

from shared import data, db


def get_reports(user_id):
    # The reports of one student (oldest first).
    return db.list_reports(user_id)


def add_report(user_id, title, original_name, file_bytes, note=""):
    db.add_report(user_id, title, original_name, file_bytes, note)


def get_repo():
    # The connected repository: its link, name and branch.
    if "repo" not in st.session_state:
        st.session_state.repo = {
            "url": data.REPO["url"],
            "name": data.REPO["name"],
            "branch": data.REPO["branch"],
        }
    return st.session_state.repo
