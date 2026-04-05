from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from backend.database import Base

class Response(Base):
    """
    To store a candidate's answer for a specific question in a session.
    """
    __tablename__ = "responses"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("sessions.id"), index=True)
    question_id = Column(Integer, ForeignKey("questions.id"), index=True)
    
    selected_option = Column(String, nullable=True) # e.g., 'A', 'B', 'C', 'D'
    is_flagged = Column(Boolean, default=False) # For 'flag for review'
