import sqlite3

def init_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS certificates(
        certificate_id TEXT PRIMARY KEY,
        student_name TEXT,
        course_name TEXT,
        college_name TEXT
    )
    """)

    conn.commit()
    conn.close()