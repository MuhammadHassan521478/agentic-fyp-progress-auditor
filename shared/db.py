# ---------------------------------------------------------------------------
# Database (SQLite) for users and reports
# ---------------------------------------------------------------------------
# SQLite keeps everything in one file, so there is nothing to install.
# The file is created by itself the first time the app runs:
#     data/fyp_auditor.db      (users and reports)
#     uploads/                 (the report files that students upload)
#
# Passwords are never saved as plain text. We save a salted hash instead,
# so even the database file does not show anybody's password.

import hashlib
import hmac
import os
import re
import secrets
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

from shared import data

# The main project folder (one level above the "shared" folder).
PROJECT_DIR = Path(__file__).resolve().parent.parent
# Where the data lives. You can change it with the FYP_DATA_DIR setting (used for testing).
DATA_ROOT = Path(os.environ.get("FYP_DATA_DIR", PROJECT_DIR))
DB_PATH = DATA_ROOT / "data" / "fyp_auditor.db"
UPLOAD_DIR = DATA_ROOT / "uploads"

# How many times the password is mixed. A bigger number is slower for attackers.
HASH_ROUNDS = 200_000

# The tables of the database, written as SQL statements.
SCHEMA_STATEMENTS = (
    "CREATE TABLE IF NOT EXISTS users ("
    "id INTEGER PRIMARY KEY AUTOINCREMENT, "
    "role TEXT NOT NULL CHECK (role IN ('student', 'supervisor')), "
    "full_name TEXT NOT NULL, "
    "email TEXT NOT NULL UNIQUE, "
    "extra TEXT, "                       # registration number (student) or department (supervisor)
    "password_salt TEXT NOT NULL, "
    "password_hash TEXT NOT NULL, "
    "created_at TEXT NOT NULL)",

    "CREATE TABLE IF NOT EXISTS reports ("
    "id INTEGER PRIMARY KEY AUTOINCREMENT, "
    "user_id INTEGER NOT NULL REFERENCES users(id), "
    "title TEXT NOT NULL, "
    "original_name TEXT NOT NULL, "
    "stored_path TEXT, "                 # empty for the sample reports (they have no real file)
    "size_bytes INTEGER NOT NULL, "
    "note TEXT, "
    "status TEXT NOT NULL DEFAULT 'pending', "
    "summary TEXT, "
    "submitted_at TEXT NOT NULL)",
)

# Accounts that are created the first time, so the demo always has someone to log in with.
DEMO_USERS = (
    ("student", "Demo Student", "student@kust.edu.pk", "Student123", "SE120230000"),
    ("supervisor", "Dr. Rabia Khan", "supervisor@kust.edu.pk", "Supervisor123", "Institute of Computing"),
)


# ---- Basic helpers ----
def now_text():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def human_size(num_bytes):
    # Turn a number of bytes into text like "310 KB" or "2.4 MB".
    if num_bytes >= 1024 * 1024:
        return f"{num_bytes / (1024 * 1024):.1f} MB"
    return f"{max(1, round(num_bytes / 1024))} KB"


def connect():
    # Open the database file (and create its folder if it is missing).
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def hash_password(password, salt_hex=None):
    # Returns (salt, hash) as text. A new random salt is made when none is given.
    salt = bytes.fromhex(salt_hex) if salt_hex else secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, HASH_ROUNDS)
    return salt.hex(), digest.hex()


# ---- Setup ----
def init_db():
    # Create the tables if they do not exist, and add the demo data the first time.
    with closing(connect()) as conn:
        with conn:
            for statement in SCHEMA_STATEMENTS:
                conn.execute(statement)
            seed_demo_data(conn)


def seed_demo_data(conn):
    if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] > 0:
        return

    student_id = None
    for role, name, email, password, extra in DEMO_USERS:
        salt, digest = hash_password(password)
        cursor = conn.execute(
            "INSERT INTO users (role, full_name, email, extra, password_salt, password_hash, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (role, name, email, extra, salt, digest, now_text()),
        )
        if role == "student":
            student_id = cursor.lastrowid

    # Give the demo student the sample reports, so the history page is not empty.
    for report in data.REPORTS:
        submitted = datetime.strptime(f"{report['submitted']} 2026", "%b %d %Y").strftime("%Y-%m-%d 00:00:00")
        number, unit = report["size"].split()
        size_bytes = int(float(number) * (1024 * 1024 if unit == "MB" else 1024))
        conn.execute(
            "INSERT INTO reports (user_id, title, original_name, stored_path, size_bytes, note, status, summary, submitted_at) "
            "VALUES (?, ?, ?, NULL, ?, '', ?, ?, ?)",
            (student_id, report["title"], report["file"], size_bytes,
             report["status"], report["summary"], submitted),
        )


# ---- Users ----
def create_user(role, full_name, email, password, extra):
    # Save a new account. Returns (True, "") or (False, "message").
    salt, digest = hash_password(password)
    try:
        with closing(connect()) as conn:
            with conn:
                conn.execute(
                    "INSERT INTO users (role, full_name, email, extra, password_salt, password_hash, created_at) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (role.lower(), full_name, email.lower(), extra, salt, digest, now_text()),
                )
    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."
    return True, ""


def authenticate(email, password):
    # Check the email and password. Returns the account (without the password) or None.
    with closing(connect()) as conn:
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email.lower(),)).fetchone()
    if row is None:
        return None

    _, digest = hash_password(password, row["password_salt"])
    if not hmac.compare_digest(digest, row["password_hash"]):
        return None
    return {"id": row["id"], "role": row["role"], "full_name": row["full_name"], "email": row["email"]}


def email_exists(email):
    with closing(connect()) as conn:
        row = conn.execute("SELECT 1 FROM users WHERE email = ?", (email.lower(),)).fetchone()
    return row is not None


def update_password(email, new_password):
    # Save a new password for an account. Returns True if the account was found.
    salt, digest = hash_password(new_password)
    with closing(connect()) as conn:
        with conn:
            cursor = conn.execute(
                "UPDATE users SET password_salt = ?, password_hash = ? WHERE email = ?",
                (salt, digest, email.lower()),
            )
    return cursor.rowcount > 0


# ---- Reports ----
def add_report(user_id, title, original_name, file_bytes, note=""):
    # Save the file in the uploads folder and add a row to the reports table.
    safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", Path(original_name).name)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    user_folder = UPLOAD_DIR / str(user_id)
    user_folder.mkdir(parents=True, exist_ok=True)
    file_path = user_folder / f"{stamp}_{safe_name}"
    file_path.write_bytes(file_bytes)

    with closing(connect()) as conn:
        with conn:
            conn.execute(
                "INSERT INTO reports (user_id, title, original_name, stored_path, size_bytes, note, status, summary, submitted_at) "
                "VALUES (?, ?, ?, ?, ?, ?, 'pending', 'Waiting for the AI audit', ?)",
                (user_id, title, original_name, str(file_path.relative_to(DATA_ROOT)),
                 len(file_bytes), note, now_text()),
            )


def list_reports(user_id):
    # All reports of one student, oldest first, in the shape the pages expect.
    with closing(connect()) as conn:
        rows = conn.execute(
            "SELECT * FROM reports WHERE user_id = ? ORDER BY submitted_at, id", (user_id,)
        ).fetchall()

    reports = []
    for row in rows:
        submitted = datetime.strptime(row["submitted_at"], "%Y-%m-%d %H:%M:%S").strftime("%b %d")
        reports.append({
            "title": row["title"],
            "submitted": submitted,
            "file": row["original_name"],
            "size": human_size(row["size_bytes"]),
            "status": row["status"],
            "summary": row["summary"] or "",
        })
    return reports
