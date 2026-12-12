import sqlite3
from datetime import date

CATEGORIES = ("food", "travel", "bills", "shop", "other")
SCHEMA = """CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY, spent_on TEXT NOT NULL,
    amount REAL NOT NULL CHECK (amount > 0),
    category TEXT NOT NULL)"""

def connect(path="expenses.db"):
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.execute(SCHEMA)
    return con

def add(con, amount: float, category: str, day=None):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if category not in CATEGORIES:
        raise ValueError(f"unknown category {category!r}")
    day = day or date.today().isoformat()
    sql = "INSERT INTO expenses VALUES (NULL, ?, ?, ?)"
    with con:
        cur = con.execute(sql, (day, amount, category))
    return cur.lastrowid

def list_month(con, month: str):            # month = "2026-12"
    sql = ("SELECT * FROM expenses WHERE spent_on LIKE ? "
           "ORDER BY spent_on, id")
    return con.execute(sql, (month + "-%",)).fetchall()

def update_amount(con, eid: int, amt: float) -> bool:
    sql = "UPDATE expenses SET amount = ? WHERE id = ?"
    with con:
        return con.execute(sql, (amt, eid)).rowcount == 1

def delete(con, eid: int) -> bool:
    sql = "DELETE FROM expenses WHERE id = ?"
    with con:
        return con.execute(sql, (eid,)).rowcount == 1

def report(con, month: str):
    sql = """
    SELECT category, COUNT(*) AS n, SUM(amount) AS total
    FROM expenses WHERE spent_on LIKE ?
    GROUP BY category ORDER BY total DESC"""
    return con.execute(sql, (month + "-%",)).fetchall()
