import sqlite3
import json

with open("donation.json") as f:
    donations = json.load(f)

conn = sqlite3.connect("donations.db")

for donation in donations:
    conn.execute(
        "INSERT INTO donations (name, amount) VALUES (?, ?)",
        (donation["name"], donation["amount"])
    )

conn.commit()
conn.close()
print("Moved", len(donations), "donations!")