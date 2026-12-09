from fastmcp import FastMCP
import os
import sqlite3

mcp = FastMCP("ExpenseTracker Server")

DB_PATH = os.path.join(os.path.dirname(__file__), "expense.db")

def init_db():
    """Initialize the database and create the expenses table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            subcategory TEXT DEFAULT '',
            note TEXT DEFAULT ''
        )
    ''')

init_db()

@mcp.tool
def add_expense(date, amount, category, subcategory="", note= ''):
    """Add an expense to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO expenses (date, amount, category, subcategory, note)
        VALUES (?, ?, ?, ?, ?)
    ''', (date, amount, category, subcategory, note))
    return {"status": "ok", "id": cursor.lastrowid}

@mcp.tool
def list_expenses():
    """List all expenses in the database."""
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute('SELECT id, date, amount, category, subcategory, note FROM expenses ORDER BY id ASC')
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]



if __name__ == "__main__":
    mcp.run()