from sqlalchemy import Column, Integer, String
from backend.database import Base

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String, nullable=True)

class TimerSetting(Base):
    __tablename__ = "timer_settings"
    
    id = Column(Integer, primary_key=True, index=True)
    category_name = Column(String, index=True)
    minutes = Column(Integer, default=30)
