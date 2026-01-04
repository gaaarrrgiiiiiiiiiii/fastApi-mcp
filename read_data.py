import sqlite3

conn = sqlite3.connect("accounting.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM transactions")
rows = cursor.fetchall()

for row in rows:
    print(row)


cursor.execute("SELECT * FROM inventory")
rs = cursor.fetchall()

for r in rs:
    print(r)


cursor.execute("SELECT * FROM accounts")
datas = cursor.fetchall()

for data in datas:
    print(data)

    
conn.close()
