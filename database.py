import sqlite3
import bcrypt

DB_NAME = "passwords.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            password_hash BLOB NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

def save_password(password):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    hashed = hash_password(password)

    c.execute("INSERT INTO passwords (password_hash) VALUES (?)", (hashed,))
    conn.commit()
    conn.close()

def password_used_before(password):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("SELECT password_hash FROM passwords")
    rows = c.fetchall()
    conn.close()

    for row in rows:
        if bcrypt.checkpw(password.encode(), row[0]):
            return True

    return False