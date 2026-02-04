# utils/helpers.py
from datetime import datetime
import os

# ---------------- DATE HELPERS ----------------
def format_date(date_str):
    """Convert YYYY-MM-DD string to readable format."""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%d %b %Y")
    except Exception:
        return date_str

def get_today():
    """Return today's date in YYYY-MM-DD format."""
    return datetime.now().strftime("%Y-%m-%d")

# ---------------- EMOJI HELPERS ----------------
CATEGORY_EMOJIS = {
    "Food": "🍔",
    "Transport": "🚌",
    "Shopping": "🛍️",
    "Bills": "💡",
    "Entertainment": "🎬",
    "Health": "💊",
    "Other": "📌"
}

def get_category_emoji(category):
    """Return emoji for category."""
    return CATEGORY_EMOJIS.get(category, "📌")

# ---------------- ALERT HELPERS ----------------
def budget_alert(total, budget_limit):
    """Return alert message if budget exceeded."""
    if total > budget_limit:
        return f"⚠️ Alert: You crossed your budget limit ({budget_limit})!"
    return f"✅ Within budget. Current total: {total}"

# ---------------- FILE HELPERS ----------------
def ensure_folder(path):
    """Create folder if not exists."""
    if not os.path.exists(path):
        os.makedirs(path)

# ---------------- EXPORT HELPERS ----------------
def export_to_csv(expenses, filename="expenses_export.csv"):
    """Export expenses list to CSV file."""
    import csv
    ensure_folder("exports")
    filepath = os.path.join("exports", filename)

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Amount", "Category", "Note", "Payment Method", "Date"])
        for exp in expenses:
            writer.writerow(exp)
    return filepath