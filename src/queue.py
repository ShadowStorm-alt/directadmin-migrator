import sqlite3

DB = "data/migration.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS queue (
        id INTEGER PRIMARY KEY,
        user TEXT,
        status TEXT DEFAULT 'PENDING'
    )''')
    conn.commit()
    conn.close()
