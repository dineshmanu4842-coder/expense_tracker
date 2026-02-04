# config.py
import os

# ---------------- APP CONFIG ----------------
APP_NAME = "Expense Tracker"
VERSION = "1.0"

# ---------------- DATABASE CONFIG ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "expense_tracker.db")

# ---------------- USER SETTINGS ----------------
DEFAULT_BUDGET_LIMIT = 5000.0   # Default monthly budget
DEFAULT_PAYMENT_METHODS = ["Cash", "Card", "UPI", "NetBanking"]

# ---------------- UI SETTINGS ----------------
ENABLE_DARK_MODE = True
FULLSCREEN_DEFAULT = False

# ---------------- EXPORT SETTINGS ----------------
EXPORT_FOLDER = os.path.join(BASE_DIR, "exports")
EXPORT_FILENAME = "expenses_export.csv"

# ---------------- LOGGING ----------------
LOG_FILE = os.path.join(BASE_DIR, "app.log")