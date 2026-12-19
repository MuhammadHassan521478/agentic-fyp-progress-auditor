# ---------------------------------------------------------------------------
# Sample data for the whole app
# ---------------------------------------------------------------------------
# Every page reads its numbers and texts from this file.
# Later, replace these lists with real data from your database.

from shared.styles import AMBER, BLUE, GREEN, ORANGE, PURPLE, SLATE

# ---- Users (demo) ----
STUDENT_DISPLAY_NAME = "Student (Group 3)"
SUPERVISOR_DISPLAY_NAME = "Dr. Rabia Khan"

# ---- Left menu for each role ----
NAV_ITEMS = {
    "student": ["Dashboard", "My project", "Milestones", "Reports", "Repository", "Feedback"],
    "supervisor": ["Dashboard", "Groups", "Milestones", "Reports", "Audits", "Feedback"],
}

# ---- Page titles shown in the top bar ----
# Pages that are not listed here use their menu name as the title.
PAGE_TITLES = {
    ("student", "Dashboard"): "Student Dashboard",
    ("supervisor", "Dashboard"): "Supervisor Dashboard",
    ("supervisor", "Audits"): "Audit Results",
    ("student", "Reports"): "Progress Reports",
    ("student", "Repository"): "My Repository",
}

# ---------------------------------------------------------------------------
# Student dashboard data
# ---------------------------------------------------------------------------
PROJECT_PROGRESS = 62          # shown as a percentage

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
    "url": "https://github.com/group3/agentic-fyp-demo",
    "name": "agentic-fyp-demo",
    "branch": "main",
    "commits_this_week": 14,
    "daily_commits": [3, 6, 2, 8, 4, 9, 5],   # one number for each day
    "last_commit": "Add login endpoint (2 days ago)",
}

# Each task has a text and a color for its small box.
PENDING_TASKS = [
    ("Write tests for login endpoint", ORANGE),
    ("Submit Progress Report 5",       BLUE),
    ("Update README with setup steps", SLATE),
]

# ---------------------------------------------------------------------------
# Supervisor dashboard data
# ---------------------------------------------------------------------------
# Status can be: "on_track", "check" or "overdue".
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

# Warning cards: (title, message, color)
ALERTS = [
    ("Group 4", 'Milestone "Database design" is 5 days past its deadline.', ORANGE),
    ("Group 2", "No repository activity for 12 days.", AMBER),
    ("Group 5", 'Report says "login complete"; repository evidence is partial.', PURPLE),
]

# Commits in each of the last 8 weeks (all groups together).
WEEKLY_COMMITS = [12, 18, 9, 22, 15, 26, 19, 31]

# AI audit results for all groups.
AUDIT_RESULTS = {"supported": 18, "partial": 7, "insufficient": 4}

# ---------------------------------------------------------------------------
# Audit results page data
# ---------------------------------------------------------------------------
AUDIT_GROUP_NAME = "Group 3: Hospital Portal"
AUDIT_REPORT_NAME = "Progress Report 3 vs repository evidence"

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

NOTICE_TEXT = (
    "These are AI-assisted observations based on the report and repository. "
    "Insufficient evidence means the system could not confirm, "
    "not that work is missing."
)

# ---------------------------------------------------------------------------
# Badge looks (text and color) used by the tables
# ---------------------------------------------------------------------------
GROUP_STATUS_LOOK = {
    "on_track": ("On track", GREEN),
    "check":    ("Check", AMBER),
    "overdue":  ("Overdue", ORANGE),
}

RESULT_LOOK = {
    "supported":    ("Supported", GREEN),
    "partial":      ("Partially supported", AMBER),
    "insufficient": ("Insufficient evidence", SLATE),
}

# ---------------------------------------------------------------------------
# Demo reset code for the Forgot password page
# ---------------------------------------------------------------------------
# No email is really sent yet, so this fixed code is shown on screen.
DEMO_RESET_CODE = "123456"

# ---------------------------------------------------------------------------
# Student reports page data
# ---------------------------------------------------------------------------
NEXT_REPORT_DUE = "Nov 15"

# Status can be: "supported", "partial", "insufficient" or "pending".
REPORTS = [
    {"title": "Progress Report 1", "submitted": "Sep 12", "file": "progress_report_1.pdf",
     "size": "310 KB", "status": "supported", "summary": "4 of 4 claims supported"},
    {"title": "Progress Report 2", "submitted": "Oct 02", "file": "progress_report_2.pdf",
     "size": "420 KB", "status": "supported", "summary": "5 of 6 claims supported"},
    {"title": "Progress Report 3", "submitted": "Oct 20", "file": "progress_report_3.docx",
     "size": "275 KB", "status": "partial", "summary": "2 of 5 claims supported"},
    {"title": "Progress Report 4", "submitted": "Nov 08", "file": "progress_report_4.pdf",
     "size": "390 KB", "status": "pending", "summary": "Waiting for the AI audit"},
]

# Badge text and color for each report status.
REPORT_STATUS_LOOK = {
    "supported":    ("Supported", GREEN),
    "partial":      ("Partially supported", AMBER),
    "insufficient": ("Insufficient evidence", SLATE),
    "pending":      ("Awaiting audit", BLUE),
}

# Advice shown next to the upload form.
REPORT_TIPS = [
    "Use a PDF or DOCX file, up to 10 MB.",
    "Write clear claims, for example: Login module completed.",
    "Push your latest code to GitHub before you submit.",
    "Give each report a clear title, such as Progress Report 5.",
]

# ---------------------------------------------------------------------------
# Student repository page data
# ---------------------------------------------------------------------------
STUDENT_WEEKLY_COMMITS = [5, 9, 4, 12, 8, 15, 11, 14]

REPO_STATS = {"total_commits": 86, "contributors": 3, "last_commit": "2 days ago"}

# Latest commits: (message, author, when)
RECENT_COMMITS = [
    ("Add login endpoint", "Ali", "2 days ago"),
    ("Fix password hashing bug", "Sara", "3 days ago"),
    ("Create dashboard layout", "Usman", "4 days ago"),
    ("Update database models", "Ali", "6 days ago"),
    ("Set up API routes", "Sara", "8 days ago"),
]

# Files and folders the AI looks for: (name, found, note)
REPO_FILES = [
    ("login.py", True, "Authentication code"),
    ("auth_service.py", True, "Password and token logic"),
    ("models/", True, "6 database tables"),
    ("dashboard.py", True, "Dashboard pages (charts missing)"),
    ("README.md", True, "Setup steps still missing"),
    ("tests/", False, "No test files found yet"),
]
