from flask import Flask, render_template, request, redirect
import sqlite3
import random

app = Flask(__name__)
NUMBER = random.randint(1, 50)

def get_db():
    return sqlite3.connect("database.db")

@app.route("/", methods=["GET", "POST"])
def index():
    global NUMBER
    message = ""

    if request.method == "POST":
        guess = int(request.form["guess"])

        if guess == NUMBER:
            name = request.form["name"]
            score = random.randint(1, 100)
            db = get_db()
            cursor = db.cursor()
            cursor.execute("INSERT INTO scores (name, score) VALUES (?, ?)", (name, score))
            db.commit()
            NUMBER = random.randint(1, 50)
            return redirect("/leaderboard")

        elif guess < NUMBER:
            message = "Daha büyük bir sayı dene!"
        else:
            message = "Daha küçük bir sayı dene!"

    return render_template("index.html", message=message)

@app.route("/leaderboard")
def leaderboard():
    db = get_db()
    scores = db.execute("SELECT * FROM scores ORDER BY score DESC").fetchall()
    return render_template("leaderboard.html", scores=scores)

if __name__ == "__main__":
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            score INTEGER
        )
    """)
    db.commit()
    app.run(debug=True)
