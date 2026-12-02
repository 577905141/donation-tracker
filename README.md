# Donation Tracker

A small web app for keeping track of donations. You can add a donation, edit or delete it, and see the total, the number of donations and the biggest one.

**Live site:** https://gailinggengzhi.pythonanywhere.com/donations

## Features
- Add, edit and delete donations
- Total, count and biggest donation are calculated with SQL (`SUM`, `COUNT`, `MAX`)
- Checks the form on the server: empty name, empty amount, letters, decimals, zero and negative amounts are all rejected
- Delete uses a POST form with a confirm pop-up, so a donation can't be deleted just by visiting a link
- Works on phones

## Built with
- Python and Flask
- SQLite
- HTML, CSS and Jinja templates
- Hosted on PythonAnywhere

## How it grew
I started by saving donations in a Python list, then moved them to a JSON file, and later switched to an SQLite database. `move_data.py` is the script I used to copy the old JSON data into the database.

## Run it on your computer
1. Install Flask: `pip install flask`
2. Create the database: `python create_db.py`
3. Start the app: `python app.py`
4. Open http://127.0.0.1:5000/donations

## What I learned
- How a form sends data to the server with GET and POST, and how Flask reads it with `request.form`
- Writing SQL from Python (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) and using `?` placeholders to prevent SQL injection
- Not trusting the browser: the amount box has `type="number"`, but the server still checks the value, because requests can be sent without using the page
- Deploying a Flask app and fixing file paths so the database is found on the server

## What I would improve
- Add a login so only the owner can add, edit or delete donations
- Show a friendly error message on the form page instead of a separate page
