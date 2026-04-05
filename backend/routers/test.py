from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from backend.database import get_db
from backend.models.question import Question
from backend.models.session import Session as TestSession
from backend.models.response import Response as AnswerResponse
from backend.schemas.test import QuestionResponse, SaveAnswerRequest, SubmitTestResponse
from backend.dependencies import get_current_candidate
from backend.models.candidate import Candidate
from backend.models.category import TimerSetting

router = APIRouter()

@router.post("/start")
def start_test(db: Session = Depends(get_db), current_candidate: Candidate = Depends(get_current_candidate)):
    latest_timer = db.query(TimerSetting).order_by(TimerSetting.id.desc()).first()
    timer_duration = (latest_timer.minutes * 60) if latest_timer and latest_timer.minutes > 0 else 3600

    # Check if a session already exists and isn't submitted
    existing_session = db.query(TestSession).filter(
        TestSession.candidate_id == current_candidate.id,
        TestSession.is_submitted == False
    ).first()
    
    if existing_session:
        return {
            "session_id": existing_session.id,
            "message": "Resumed existing session.",
            "timer_duration": timer_duration,
        }
        
    new_session = TestSession(candidate_id=current_candidate.id)
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    return {
        "session_id": new_session.id,
        "message": "Started new session.",
        "timer_duration": timer_duration,
    }

import random

@router.get("/questions", response_model=List[QuestionResponse])
def get_questions(db: Session = Depends(get_db), current_candidate: Candidate = Depends(get_current_candidate)):
    questions = db.query(Question).all()
    shuffled_questions = []
    
    for q in questions:
        q_dict = {
            "id": q.id,
            "category": q.category,
            "topic": q.topic,
            "question_type": q.question_type,
            "question_text": q.question_text,
            "option_a": q.option_a,
            "option_b": q.option_b,
            "option_c": q.option_c,
            "option_d": q.option_d,
        }
        
        if q.question_type != "subjective":
            opts = [q.option_a, q.option_b, q.option_c, q.option_d]
            opts = [o for o in opts if o is not None]
            random.seed(current_candidate.id + q.id)
            random.shuffle(opts)
            opts += [None] * (4 - len(opts))
            
            q_dict["option_a"] = opts[0]
            q_dict["option_b"] = opts[1]
            q_dict["option_c"] = opts[2]
            q_dict["option_d"] = opts[3]
            
        shuffled_questions.append(q_dict)
        
    return shuffled_questions

@router.post("/save-answer")
def save_answer(answer_in: SaveAnswerRequest, session_id: int, db: Session = Depends(get_db), current_candidate: Candidate = Depends(get_current_candidate)):
    # Verify session belongs to candidate
    session = db.query(TestSession).filter(TestSession.id == session_id, TestSession.candidate_id == current_candidate.id).first()
    if not session or session.is_submitted:
        raise HTTPException(status_code=400, detail="Invalid session or test already submitted")
        
    # Check if response exists
    response = db.query(AnswerResponse).filter(
        AnswerResponse.session_id == session_id,
        AnswerResponse.question_id == answer_in.question_id
    ).first()
    
    if response:
        response.selected_option = answer_in.selected_option
        response.is_flagged = answer_in.is_flagged
    else:
        response = AnswerResponse(
            session_id=session_id,
            question_id=answer_in.question_id,
            selected_option=answer_in.selected_option,
            is_flagged=answer_in.is_flagged
        )
        db.add(response)
        
    db.commit()
    return {"message": "Answer saved"}

@router.post("/submit", response_model=SubmitTestResponse)
def submit_test(session_id: int, db: Session = Depends(get_db), current_candidate: Candidate = Depends(get_current_candidate)):
    session = db.query(TestSession).filter(TestSession.id == session_id, TestSession.candidate_id == current_candidate.id).first()
    if not session or session.is_submitted:
        raise HTTPException(status_code=400, detail="Invalid session or test already submitted")
        
    # Calculate score
    responses = db.query(AnswerResponse).filter(AnswerResponse.session_id == session_id).all()
    questions = db.query(Question).all()
    question_map = {q.id: q.correct_answer for q in questions}
    
    correct_count = 0
    attempted_count = 0
    for r in responses:
        selected = (r.selected_option or "").strip()
        if not selected:
            continue
        attempted_count += 1
        if selected.lower() == str(question_map.get(r.question_id, "")).strip().lower():
            correct_count += 1
            
    total = len(questions)
    wrong_count = max(attempted_count - correct_count, 0)
    unanswered_count = max(total - attempted_count, 0)
    score = (correct_count / total) * 100 if total > 0 else 0.0
    
    session.is_submitted = True
    session.end_time = datetime.utcnow()
    session.score = score
    session.status = "completed"
    db.commit()
    
    return SubmitTestResponse(
        score=score,
        total_questions=total,
        attempted_answers=attempted_count,
        correct_answers=correct_count,
        wrong_answers=wrong_count,
        unanswered_questions=unanswered_count,
        message="Test submitted successfully"
    )
