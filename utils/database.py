import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "jobs.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        title TEXT,
        location TEXT,
        platform TEXT,
        link TEXT UNIQUE,
        first_seen TEXT,
        last_seen TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_jobs(jobs):

    conn = get_connection()
    cursor = conn.cursor()

    for job in jobs:

        try:
            cursor.execute("""
            INSERT INTO jobs (
                company, title, location, platform, link, first_seen, last_seen
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                job["Company"],
                job["Title"],
                job["Location"],
                job["Platform"],
                job["Link"],
                datetime.now(),
                datetime.now()
            ))

        except sqlite3.IntegrityError:
            # job already exists → update last_seen
            cursor.execute("""
            UPDATE jobs
            SET last_seen = ?
            WHERE link = ?
            """, (
                datetime.now(),
                job["Link"]
            ))

    conn.commit()
    conn.close()