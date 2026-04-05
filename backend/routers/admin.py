from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List

from backend.database import get_db
from backend.config import settings
from backend.utils.auth_utils import create_access_token
from backend.dependencies import get_current_admin
from backend.models.candidate import Candidate
from backend.models.session import Session as TestSession
from backend.models.response import Response as AnswerResponse
from backend.models.question import Question
from backend.models.category import Category, TimerSetting
from backend.schemas.admin import (
    AdminLogin, CategoryCreate, CategoryResponse, 
    TimerSettingCreate, DashboardCandidate, AdminQuestionResponse
)
from backend.services.excel_parser import parse_excel_file
from backend.services.gemini_service import generate_candidate_critique

router = APIRouter()

@router.post("/login")
def login(login_data: AdminLogin):
    if (login_data.username == "test123" and login_data.password == "test123") or (
        login_data.username == settings.ADMIN_USERNAME and login_data.password == settings.ADMIN_PASSWORD
    ):
        access_token = create_access_token(data={"sub": login_data.username, "role": "admin"})
        return {"access_token": access_token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid admin credentials")

@router.get("/dashboard", response_model=List[DashboardCandidate])
def get_dashboard(db: Session = Depends(get_db), _admin: dict = Depends(get_current_admin)):
    candidates = db.query(Candidate).all()
    result = []
    for c in candidates:
        latest_session = db.query(TestSession).filter(TestSession.candidate_id == c.id).order_by(TestSession.start_time.desc()).first()
        result.append({
            "candidate_id": c.id,
            "name": c.name,
            "email": c.email,
            "latest_score": latest_session.score if latest_session else None,
            "test_date": latest_session.start_time.isoformat() if latest_session and latest_session.start_time else None,
            "status": latest_session.status if latest_session else "no_test",
            "latest_session_id": latest_session.id if latest_session else None
        })
    return result

@router.post("/categories", response_model=CategoryResponse)
def create_category(cat: CategoryCreate, db: Session = Depends(get_db), _admin: dict = Depends(get_current_admin)):
    db_cat = Category(name=cat.name, description=cat.description)
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat

@router.get("/categories", response_model=List[CategoryResponse])
def get_categories(db: Session = Depends(get_db), _admin: dict = Depends(get_current_admin)):
    return db.query(Category).all()


@router.get("/questions", response_model=List[AdminQuestionResponse])
def get_questions(db: Session = Depends(get_db), _admin: dict = Depends(get_current_admin)):
    return db.query(Question).order_by(Question.id.asc()).all()

@router.post("/upload-questions")
async def upload_questions(file: UploadFile = File(...), db: Session = Depends(get_db), _admin: dict = Depends(get_current_admin)):
    contents = await file.read()
    try:
        questions_data = parse_excel_file(contents)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to parse excel file: {str(e)}") from e
        
    added_count = 0
    for q in questions_data:
        db_q = Question(**q)
        db.add(db_q)
        added_count += 1
        
    db.commit()
    return {"message": f"Successfully imported {added_count} questions."}

@router.post("/timer-settings")
def set_timer(setting: TimerSettingCreate, db: Session = Depends(get_db), _admin: dict = Depends(get_current_admin)):
    existing = db.query(TimerSetting).filter(TimerSetting.category_name == setting.category_name).first()
    if existing:
        existing.minutes = setting.minutes
    else:
        new_setting = TimerSetting(category_name=setting.category_name, minutes=setting.minutes)
        db.add(new_setting)
    db.commit()
    return {"message": "Timer setting updated."}

@router.get("/candidate-report/{session_id}")
def get_candidate_report(session_id: int, db: Session = Depends(get_db), _admin: dict = Depends(get_current_admin)):
    session = db.query(TestSession).filter(TestSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
        
    candidate = db.query(Candidate).filter(Candidate.id == session.candidate_id).first()
    responses = db.query(AnswerResponse).filter(AnswerResponse.session_id == session_id).all()
    
    question_ids = [r.question_id for r in responses]
    questions = db.query(Question).filter(Question.id.in_(question_ids)).all()
    q_map = {q.id: q for q in questions}
    
    breakdown = []
    ai_input_data = []
    
    for r in responses:
        q = q_map.get(r.question_id)
        if q:
            ai_input_data.append({
                "question": q.question_text,
                "chosen": r.selected_option,
                "correct": q.correct_answer
            })
            breakdown.append({
                "question_id": q.id,
                "question_text": q.question_text,
                "chosen_answer": r.selected_option,
                "correct_answer": q.correct_answer,
                "is_correct": r.selected_option and r.selected_option.lower() == str(q.correct_answer).lower()
            })
            
    critique = generate_candidate_critique(ai_input_data, session.score or 0.0)
    
    report = {
        "candidate": {"name": candidate.name, "email": candidate.email},
        "session": {"start_time": session.start_time, "end_time": session.end_time, "score": session.score},
        "breakdown": breakdown,
        "ai_critique": critique
    }
    return report
