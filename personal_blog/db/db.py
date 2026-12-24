import sqlite3

def get_connection():
    conn = sqlite3.connect("blog.db")
    conn.row_factory = sqlite3.Row # so we can do article["title"] instead of article[0]

    conn.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            date TEXT NOT NULL,
            content TEXT NOT NULL)
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL)
    """)
    conn.commit()
    return conn


