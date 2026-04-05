from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Interview Screening API Running"}

@app.get("/questions")
def get_questions():
    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM questions")
    data = cursor.fetchall()

    conn.close()

    return {"questions": data}
@app.get("/start-test")
def start_test():

    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM questions ORDER BY RANDOM() LIMIT 20")

    data = cursor.fetchall()

    conn.close()

    return {"test_questions": data}
  
 