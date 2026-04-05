import pandas as pd
import sqlite3

# connect to database (creates it if it doesn't exist)
conn = sqlite3.connect("interview.db")
cursor = conn.cursor()

# create questions table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS questions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    topic TEXT,
    question_type TEXT,
    question TEXT,
    optionA TEXT,
    optionB TEXT,
    optionC TEXT,
    optionD TEXT,
    correct_answer TEXT
)
""")
conn.commit()

# read excel file
df = pd.read_excel("test_questions.xlsx")

for index, row in df.iterrows():
    cursor.execute("""
    INSERT INTO questions(
    category,
    topic,
    question_type,
    question,
    optionA,
    optionB,
    optionC,
    optionD,
    correct_answer
    )
    VALUES (?,?,?,?,?,?,?,?,?)
    """, (
        row["Category"],
        row["Topic"],
        row["QuestionType"],
        row["Question"],
        row["OptionA"],
        row["OptionB"],
        row["OptionC"],
        row["OptionD"],
        row["CorrectAnswer"]
    ))

conn.commit()
conn.close()

print("Excel questions uploaded successfully!")