import sqlite3

def connect_db():
    return sqlite3.connect("data.db")


def create_table():
    conn = connect_db()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users(
            username TEXT,
            password TEXT,
            question TEXT,
            answer TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_user(username, password, question, answer):
    conn = connect_db()
    c = conn.cursor()
    c.execute("INSERT INTO users VALUES (?, ?, ?, ?)",
              (username, password, question, answer.lower()))
    conn.commit()
    conn.close()


def login_user(username, password):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?",
              (username, password))
    data = c.fetchone()
    conn.close()
    return data


def get_question(username):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT question FROM users WHERE username=?", (username,))
    data = c.fetchone()
    conn.close()
    return data


def verify_answer(username, answer):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND answer=?",
              (username, answer.lower()))
    data = c.fetchone()
    conn.close()
    return data


def reset_password(username, new_pass):
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE users SET password=? WHERE username=?",
              (new_pass, username))
    conn.commit()
    conn.close()