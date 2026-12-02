import sqlite3
from getpass import getpass
from werkzeug.security import generate_password_hash

conn = sqlite3.connect("donations.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password_hash TEXT
    )
""")

username = input("Username: ")
password = getpass("Password: ")

conn.execute(
    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
    (username, generate_password_hash(password))
)
conn.commit()
conn.close()
print("User created!")