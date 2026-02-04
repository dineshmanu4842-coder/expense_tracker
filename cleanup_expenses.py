# cleanup_expense.py
import sqlite3
from datetime import datetime, timedelta
from config import DB_PATH

def cleanup_old_expenses(days=365):
    """
    Delete expenses older than given days (default: 1 year).
    """
    cutoff_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE date < ?", (cutoff_date,))
    deleted_count = cur.rowcount
    conn.commit()
    conn.close()
    return deleted_count

def cleanup_by_category(category):
    """
    Delete all expenses of a given category.
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE category=?", (category,))
    deleted_count = cur.rowcount
    conn.commit()
    conn.close()
    return deleted_count

def cleanup_by_user(user_id):
    """
    Delete all expenses of a given user.
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE user_id=?", (user_id,))
    deleted_count = cur.rowcount
    conn.commit()
    conn.close()
    return deleted_count

if __name__ == "__main__":
    print("🧹 Expense Cleanup Utility")
    deleted = cleanup_old_expenses(365)   # default: delete >1 year old
    print(f"Deleted {deleted} old expenses.")