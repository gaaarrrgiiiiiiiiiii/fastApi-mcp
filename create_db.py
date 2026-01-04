import sqlite3


conn=sqlite3.connect("accounting.db")


cursor=conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    narration TEXT,
    amount REAL,
    payment_mode TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    head TEXT
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT UNIQUE,
    quantity REAL,
    unit TEXT
)
""")





conn.commit()
conn.close()