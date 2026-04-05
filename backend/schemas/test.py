from pydantic import BaseModel
from typing import List, Optional

class QuestionResponse(BaseModel):
    id: int
    category: Optional[str] = None
    topic: Optional[str] = None
    question_type: Optional[str] = None
    question_text: Optional[str] = None
    option_a: Optional[str] = None
    option_b: Optional[str] = None
    option_c: Optional[str] = None
    option_d: Optional[str] = None

    class Config:
        from_attributes = True # updated for pydantic v2

class SaveAnswerRequest(BaseModel):
    question_id: int
    selected_option: Optional[str] = None
    is_flagged: bool = False

class SubmitTestResponse(BaseModel):
    score: float
    total_questions: int
    attempted_answers: int
    correct_answers: int
    wrong_answers: int
    unanswered_questions: int
    message: str
