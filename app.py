from flask import Flask, request, redirect, render_template, session

import sqlite3
import os
from werkzeug.security import check_password_hash
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "donations.db")
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-key")



@app.route("/")
def home():
    return 'Welcome to my donation tracker! <a href="/donations">See donations</a>'

@app.route("/donations")
def show_donations():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    donations = conn.execute("SELECT * FROM donations").fetchall()
    total = conn.execute("SELECT SUM(amount) FROM donations").fetchone()[0] or 0
    count = conn.execute("SELECT COUNT(*) FROM donations").fetchone()[0] 
    biggest = conn.execute("SELECT MAX(amount) FROM donations").fetchone()[0] or 0
    conn.close()


   

    return render_template("donations.html", donations=donations, total=total, count=count, biggest=biggest)

@app.route("/add", methods=["GET", "POST"])
def add_donation():
    
    if "user" not in session:
        return redirect("/login")
    
    if request.method == "POST":
        name = request.form["name"]
        if name == "":
            return 'Please enter a name. <a href="/add">Try again</a>'
        amount_text = request.form["amount"]
        if amount_text=="" :
           return  'Please enter an amount. <a href="/add">Try again</a>'
        
        if not amount_text.isdigit():
            return 'Please enter numbers only. <a href="/add">Try again</a>'
        amount = int(amount_text)
        if amount <= 0:
            return 'Please enter an amount greater than 0. <a href="/add">Try again</a>'
        conn = sqlite3.connect(DB_PATH)
        conn.execute(
            "INSERT INTO donations (name, amount) VALUES (?, ?)",
            (name, amount)
        )
        conn.commit()
        conn.close()
        return redirect("/donations")

    return render_template("add.html")
    
@app.route("/delete/<int:id>", methods=["POST"])
def delete_donation(id):
    if "user" not in session:
        return redirect("/login")
    
    
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM donations WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/donations")
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_donation(id):
    if "user" not in session:
        return redirect("/login")
    
    
    if request.method == "POST":
        name = request.form["name"]
        if name == "":
               return 'Please enter a name. <a href="/edit/' + str(id) + '">Try again</a>'
        amount_text = request.form["amount"]
        if amount_text == "":
            return 'Please enter an amount. <a href="/edit/' + str(id) + '">Try again</a>'
        if not amount_text.isdigit():
            return 'Please enter numbers only. <a href="/edit/' + str(id) + '">Try again</a>'
        amount = int(amount_text)
        if amount <= 0:
            return 'Please enter an amount greater than 0. <a href="/edit/' + str(id) + '">Try again</a>'
        conn = sqlite3.connect(DB_PATH)
        conn.execute(
            "UPDATE donations SET name = ?, amount = ? WHERE id = ?",
            (name, amount, id)
        )
        conn.commit()
        conn.close()
        return redirect("/donations")

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    donation = conn.execute("SELECT * FROM donations WHERE id = ?", (id,)).fetchone()
    
    conn.close()
    return render_template("edit.html", donation=donation)
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        conn.close()
        if user is None or not check_password_hash(user["password_hash"], password):
            return 'Wrong username or password. <a href="/login">Try again</a>'
        session["user"] = username
        return redirect("/donations")

    return render_template("login.html")
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/donations")
if __name__ == "__main__":
    app.run(debug=True)