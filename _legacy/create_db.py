import sqlite3

conn = sqlite3.connect("interview.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS categories(78
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS topics(
id INTEGER PRIMARY KEY AUTOINCREMENT,
category_id INTEGER,
name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS questions(
id INTEGER PRIMARY KEY AUTOINCREMENT,
category TEXT,
topic TEXT,
question_type TEXT,
question TEXT,
option1 TEXT,
option2 TEXT,
option3 TEXT,
option4 TEXT,
correct_answer TEXT
)
""")

conn.commit()
conn.close()

print("Tables created successfully")