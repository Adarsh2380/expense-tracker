from flask import Flask, render_template, request, redirect, g
import sqlite3

app = Flask(__name__)
DB_PATH = "/tmp/database.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, title TEXT, amount REAL, category TEXT)")
    conn.commit()
    return conn

@app.route("/")
def index():
    db = get_db()
    expenses = db.execute("SELECT * FROM expenses").fetchall()
    total = db.execute("SELECT SUM(amount) as total FROM expenses").fetchone()["total"]
    return render_template("index.html", expenses=expenses, total=total or 0)

@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"]
    amount = request.form["amount"]
    category = request.form["category"]
    db = get_db()
    db.execute("INSERT INTO expenses (title, amount, category) VALUES (?, ?, ?)",
               (title, amount, category))
    db.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run()