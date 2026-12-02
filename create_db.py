import sqlite3

conn = sqlite3.connect("donations.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS donations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        amount INTEGER
    )
""")

conn.commit()
conn.close()
print("Database created!")