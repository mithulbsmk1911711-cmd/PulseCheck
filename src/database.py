
import sqlite3


def initialize_database():

    connection = sqlite3.connect("data/pulsecheck.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            url TEXT,
            status_code INTEGER,
            response_time REAL,
            success INTEGER,
            error TEXT,
            checked_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_result(result):

    connection = sqlite3.connect("data/pulsecheck.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO checks
        (name, url, status_code, response_time, success, error)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        result.name,
        result.url,
        result.status_code,
        result.response_time,
        int(result.success),
        result.error
    ))

    connection.commit()
    connection.close()
