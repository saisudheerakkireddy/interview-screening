from pydantic import BaseModel
from typing import Optional

class AdminLogin(BaseModel):
    username: str
    password: str

class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    
    class Config:
        from_attributes = True

class TimerSettingCreate(BaseModel):
    category_name: str
    minutes: int

class TimerSettingResponse(BaseModel):
    id: int
    category_name: str
    minutes: int

    class Config:
        from_attributes = True

class DashboardCandidate(BaseModel):
    candidate_id: int
    name: str
    email: str
    latest_score: Optional[float]
    test_date: Optional[str]
    status: str
    latest_session_id: Optional[int] = None


class AdminQuestionResponse(BaseModel):
    id: int
    category: Optional[str] = None
    topic: Optional[str] = None
    question_type: Optional[str] = None
    question_text: Optional[str] = None
    option_a: Optional[str] = None
    option_b: Optional[str] = None
    option_c: Optional[str] = None
    option_d: Optional[str] = None
    correct_answer: Optional[str] = None

    class Config:
        from_attributes = True
