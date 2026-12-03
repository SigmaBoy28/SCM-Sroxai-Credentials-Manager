import sqlite3

db = sqlite3.connect("vault.db")
cursor = db.cursor()

vault_creator = """
CREATE TABLE IF NOT EXISTS credentials (
    id INTEGER PRIMARY KEY,
    Name TEXT,
    Password TEXT,
    Created_at TEXT
)
"""

