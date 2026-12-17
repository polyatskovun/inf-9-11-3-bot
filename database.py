import sqlite3

def init_db():
    with sqlite3.connect("bot.db") as conn:
        cur = conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY, username TEXT)''')
        cur.execute('''CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER,
            bank TEXT, tx_date TEXT, amount REAL,
            category TEXT, description TEXT, tx_hash TEXT UNIQUE)''')
        cur.execute('''CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER,
            title TEXT, remind_at TEXT,
            is_notified INTEGER DEFAULT 0, is_done INTEGER DEFAULT 0)''')
        conn.commit()