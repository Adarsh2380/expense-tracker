from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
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
    db = get_db()
    db.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, title TEXT, amount REAL, category TEXT)")
    db.commit()
    if __name__ == "__main__":
    app.run()