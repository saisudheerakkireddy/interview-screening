import sqlite3

conn = sqlite3.connect("interview.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM questions")

data = cursor.fetchall()

for row in data:
    print(row)