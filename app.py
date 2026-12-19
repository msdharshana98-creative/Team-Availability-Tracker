from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "members.db"


# Connect to database
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database and sample members
def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 1
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM members"
    ).fetchone()[0]

    if count == 0:
        sample_members = [
            ("Arun Kumar", "Frontend Developer", 1),
            ("Priya", "Backend Developer", 1),
            ("Rahul", "UI/UX Designer", 0),
            ("Sneha", "Python Developer", 1),
            ("Karthik", "Tester", 0),
            ("Divya", "Project Manager", 1),
            ("Vijay", "Database Developer", 0),
            ("Meena", "Full Stack Developer", 1)
        ]

        conn.executemany("""
            INSERT INTO members (name, role, available)
            VALUES (?, ?, ?)
        """, sample_members)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# GET all members
@app.route("/members", methods=["GET"])
def get_members():
    conn = get_db()

    members = conn.execute("""
        SELECT id, name, role, available
        FROM members
        ORDER BY id
    """).fetchall()

    available_count = conn.execute("""
        SELECT COUNT(*)
        FROM members
        WHERE available = 1
    """).fetchone()[0]

    conn.close()

    return jsonify({
        "members": [dict(member) for member in members],
        "available_count": available_count
    })


# PATCH member availability
@app.route("/members/<int:member_id>", methods=["PATCH"])
def update_member(member_id):

    data = request.get_json(silent=True) or {}

    if "available" not in data:
        return jsonify({
            "error": "Availability is required"
        }), 400

    available = data["available"]

    if not isinstance(available, bool):
        return jsonify({
            "error": "Availability must be true or false"
        }), 400

    conn = get_db()

    member = conn.execute("""
        SELECT id FROM members
        WHERE id = ?
    """, (member_id,)).fetchone()

    if member is None:
        conn.close()

        return jsonify({
            "error": "Member not found"
        }), 404

    conn.execute("""
        UPDATE members
        SET available = ?
        WHERE id = ?
    """, (int(available), member_id))

    conn.commit()

    updated_member = conn.execute("""
        SELECT id, name, role, available
        FROM members
        WHERE id = ?
    """, (member_id,)).fetchone()

    available_count = conn.execute("""
        SELECT COUNT(*)
        FROM members
        WHERE available = 1
    """).fetchone()[0]

    conn.close()

    return jsonify({
        "member": dict(updated_member),
        "available_count": available_count
    })


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
