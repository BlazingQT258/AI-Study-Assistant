import sqlite3

conn = sqlite3.connect("database.db")
conn.execute('''
CREATE TABLE IF NOT EXISTS memory(
id INTEGER PRIMARY KEY AUTOINCREMENT,
key TEXT,
value TEXT
)
''')
conn.commit()
conn.close()

print("Database Created")
