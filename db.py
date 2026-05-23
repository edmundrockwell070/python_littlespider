import sqlite3

DB_PATH = "books.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS Books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL UNIQUE,
                author TEXT,
                tag TEXT,
                summary TEXT
            )
            """
        )


def insert_book(title, author, tag, summary):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT OR IGNORE INTO Books (title, author, tag, summary) VALUES (?, ?, ?, ?)",
            (title, author, tag, summary),
        )


init_db()
