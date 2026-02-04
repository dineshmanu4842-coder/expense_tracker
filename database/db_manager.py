# db_manager.py
import sqlite3
from config import DB_PATH

class DBManager:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def connect(self):
        """Return a new SQLite connection."""
        return sqlite3.connect(self.db_path)

    def execute(self, query, params=(), fetchone=False, fetchall=False, commit=False):
        """
        Generic query executor.
        - query: SQL statement
        - params: tuple of parameters
        - fetchone: return single row
        - fetchall: return all rows
        - commit: commit transaction
        """
        conn = self.connect()
        cur = conn.cursor()
        cur.execute(query, params)

        result = None
        if fetchone:
            result = cur.fetchone()
        elif fetchall:
            result = cur.fetchall()

        if commit:
            conn.commit()

        conn.close()
        return result

    def init_db(self):
        """Create tables if they don't exist."""
        conn = self.connect()
        cur = conn.cursor()

        # Users table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        # Expenses table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                note TEXT,
                payment_method TEXT,
                date TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)

        conn.commit()
        conn.close()