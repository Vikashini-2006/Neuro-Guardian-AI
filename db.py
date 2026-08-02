import sqlite3

conn = sqlite3.connect("neuro_guardian.db", check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS scan_history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    time TEXT,
    type TEXT,
    target TEXT,
    status TEXT,
    risk INTEGER
)
""")

conn.commit()