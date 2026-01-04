import sqlite3

conn=sqlite3.connect("accounting.db")
cursor=conn.cursor()

# rows = [
#     ("Electricity Bill", 3200, "Bank"),
#     ("Internet Bill", 1200, "Cash"),
#     ("Stationery Purchase", 800, "Cash"),
#     ("Office Rent", 15000, "Bank"),
#     ("Client Payment", 5000, "Bank"),
#     ("Coffee Supplies", 300, "Cash"),
#     ("Software Subscription", 2500, "Bank"),
#     ("Travel Expenses", 4500, "Cash"),
#     ("Maintenance Services", 2000, "Bank"),
#     ("Miscellaneous Expenses", 600, "Cash")
# ]

# cursor.executemany("""
# INSERT INTO transactions (narration, amount, payment_mode)
# VALUES (?, ?, ?)
# """, rows)

accounts = [
    ("Cash", "Asset"),
    ("Bank", "Asset"),
    ("Capital", "Equity"),
    ("Rent Expense", "Expense"),
    ("Sales", "Income")
]

cursor.executemany("""
INSERT OR IGNORE INTO accounts (name, head)
VALUES (?, ?)
""", accounts)


inventory_items = [
    ("Rice", 50, "KG"),
    ("Milk", 20, "L"),
    ("Sugar", 30, "KG")
]

cursor.executemany("""
INSERT OR IGNORE INTO inventory (item_name, quantity, unit)
VALUES (?, ?, ?)
""", inventory_items)





conn.commit()
conn.close()
