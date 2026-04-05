from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean, Float
from backend.database import Base
from datetime import datetime

class Session(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    
    # Test session tracking
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)
    is_submitted = Column(Boolean, default=False)
    
    # Results
    score = Column(Float, nullable=True)
    
    status = Column(String, default="in_progress") # in_progress, completed, abandoned
