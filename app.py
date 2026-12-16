
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database connection
def get_db_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT NOT NULL,
            branch TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page and Search Student
@app.route("/")
def home():
    search = request.args.get("search", "").strip()

    conn = get_db_connection()

    if search:
        students = conn.execute("""
            SELECT * FROM students
            WHERE name LIKE ? OR roll_no LIKE ?
        """, ('%' + search + '%', '%' + search + '%')).fetchall()
    else:
        students = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        students=students,
        search=search
    )


# Add Student
@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    roll_no = request.form["roll_no"]
    branch = request.form["branch"]

    conn = get_db_connection()

    conn.execute("""
        INSERT INTO students (name, roll_no, branch)
        VALUES (?, ?, ?)
    """, (name, roll_no, branch))

    conn.commit()
    conn.close()

    return redirect("/")


# Delete Student
@app.route("/delete/<int:id>")
def delete_student(id):
    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Edit Student
@app.route("/edit/<int:id>")
def edit_student(id):
    conn = get_db_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?", (id,)
    ).fetchone()

    conn.close()

    if student is None:
        return redirect("/")

    return render_template(
        "edit.html",
        student=student
    )


# Update Student
@app.route("/update/<int:id>", methods=["POST"])
def update_student(id):
    name = request.form["name"]
    roll_no = request.form["roll_no"]
    branch = request.form["branch"]

    conn = get_db_connection()

    conn.execute("""
        UPDATE students
        SET name = ?, roll_no = ?, branch = ?
        WHERE id = ?
    """, (name, roll_no, branch, id))

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
