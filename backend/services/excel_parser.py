import openpyxl
from io import BytesIO
from typing import List, Dict

def parse_excel_file(file_contents: bytes) -> List[Dict]:
    """
    Parses an uploaded Excel file containing questions.
    Expected columns: Category, Topic, QuestionType, QuestionText, OptionA, OptionB, OptionC, OptionD, CorrectAnswer
    """
    wb = openpyxl.load_workbook(filename=BytesIO(file_contents), data_only=True)
    sheet = wb.active
    
    questions = []
    # Skip header row, assuming row 1 is headers
    for row in sheet.iter_rows(min_row=2, values_only=True):
        if not row[3]: # If question text is empty, skip
            continue
            
        q_data = {
            "category": str(row[0]) if row[0] is not None else None,
            "topic": str(row[1]) if row[1] is not None else None,
            "question_type": str(row[2]) if row[2] is not None else "multiple_choice",
            "question_text": str(row[3]),
            "option_a": str(row[4]) if row[4] is not None else None,
            "option_b": str(row[5]) if row[5] is not None else None,
            "option_c": str(row[6]) if row[6] is not None else None,
            "option_d": str(row[7]) if row[7] is not None else None,
        }
        
        correct_raw = str(row[8]).strip().upper() if row[8] is not None else ""
        if q_data["question_type"] != "subjective" and correct_raw in ["A", "B", "C", "D"]:
            if correct_raw == "A": q_data["correct_answer"] = q_data["option_a"]
            elif correct_raw == "B": q_data["correct_answer"] = q_data["option_b"]
            elif correct_raw == "C": q_data["correct_answer"] = q_data["option_c"]
            elif correct_raw == "D": q_data["correct_answer"] = q_data["option_d"]
        else:
            q_data["correct_answer"] = str(row[8]) if row[8] is not None else None
            
        questions.append(q_data)
        
    return questions
