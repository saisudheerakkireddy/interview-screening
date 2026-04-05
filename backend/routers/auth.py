from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from backend.database import get_db
from backend.models.candidate import Candidate
from backend.schemas.candidate import CandidateLogin, CandidateRegister, OTPVerify, Token
from backend.utils.email_service import generate_otp, send_otp_email
from backend.utils.auth_utils import create_access_token
from backend.config import settings

router = APIRouter()

@router.post("/login", response_model=Token)
def login_candidate(login_in: CandidateLogin, db: Session = Depends(get_db)):
    if login_in.user_id != "test123" or login_in.password != "test123":
        raise HTTPException(status_code=401, detail="Invalid credentials")

    candidate = db.query(Candidate).filter(Candidate.email == "test123@example.com").first()
    if not candidate:
        candidate = Candidate(
            name="test123",
            email="test123@example.com",
            is_verified=True,
        )
        db.add(candidate)
        db.commit()
        db.refresh(candidate)

    access_token = create_access_token(data={"sub": str(candidate.id), "email": candidate.email})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/register")
def register(candidate_in: CandidateRegister, db: Session = Depends(get_db)):
    candidate = db.query(Candidate).filter(Candidate.email == candidate_in.email).first()
    
    otp_code = generate_otp()
    expiry = datetime.utcnow() + timedelta(minutes=10)
    
    if candidate:
        candidate.name = candidate_in.name
        candidate.otp_code = otp_code
        candidate.otp_expiry = expiry
    else:
        candidate = Candidate(
            name=candidate_in.name,
            email=candidate_in.email,
            otp_code=otp_code,
            otp_expiry=expiry
        )
        db.add(candidate)
        
    db.commit()
    
    send_otp_email(candidate.email, otp_code)
    
    return {"message": "OTP sent to email successfully"}

@router.post("/verify", response_model=Token)
def verify_otp(verify_in: OTPVerify, db: Session = Depends(get_db)):
    candidate = db.query(Candidate).filter(Candidate.email == verify_in.email).first()
    
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
        
    if candidate.otp_code != verify_in.otp_code:
        raise HTTPException(status_code=400, detail="Invalid OTP")
        
    if candidate.otp_expiry < datetime.utcnow():
        raise HTTPException(status_code=400, detail="OTP expired")
        
    candidate.is_verified = True
    candidate.otp_code = None
    candidate.otp_expiry = None
    db.commit()
    
    access_token = create_access_token(data={"sub": str(candidate.id), "email": candidate.email})
    
    return {"access_token": access_token, "token_type": "bearer"}
