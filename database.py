
import sqlite3
from datetime import datetime

DATABASE_NAME = "file_history.db"


def create_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            operation TEXT NOT NULL,
            status TEXT NOT NULL,
            date_time TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_history(filename, operation, status):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO history
        (filename, operation, status, date_time)
        VALUES (?, ?, ?, ?)
    """, (
        filename,
        operation,
        status,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_history():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT filename, operation, status, date_time
        FROM history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    connection.close()

    return records
