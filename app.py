 
from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("notes.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/notes", methods=["GET"])
def get_notes():
    conn = sqlite3.connect("notes.db")
    conn.row_factory = sqlite3.Row

    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify([dict(note) for note in notes])


@app.route("/notes", methods=["POST"])
def save_note():
    data = request.get_json()
    note = data.get("text", "").strip()

    if not note:
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = sqlite3.connect("notes.db")
    conn.execute(
        "INSERT INTO notes (text, created_at) VALUES (?, ?)",
        (note, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully!"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
