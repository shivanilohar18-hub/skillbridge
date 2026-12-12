import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "skillbridge.db")

def create_connection():
    return sqlite3.connect(DB_PATH)

def create_table():
    connection = create_connection()
    query = """
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        skills TEXT NOT NULL
    )
    """
    connection.execute(query)
    connection.commit()
    connection.close()

def add_student(name, skills):
    connection = create_connection()

    existing = connection.execute(
        """SELECT id FROM students
        WHERE LOWER(TRIM(name)) = LOWER(TRIM(?))
        AND LOWER(TRIM(skills)) = LOWER(TRIM(?))""",
        (name, skills)
    ).fetchone()

    if existing:
        connection.close()
        return False

    connection.execute(
        "INSERT INTO students (name, skills) VALUES (?, ?)",
        (name, skills)
    )

    connection.commit()
    connection.close()
    return True

def get_students():
    connection = create_connection()
    students = connection.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()
    connection.close()
    return students