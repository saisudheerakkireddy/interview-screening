from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import jwt
from backend.config import settings
from backend.database import get_db
from backend.models.candidate import Candidate

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/admin/login")

def get_current_candidate(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        email: str = payload.get("email")
        if email is None:
            raise credentials_exception
    except jwt.PyJWTError as exc:
        raise credentials_exception from exc
        
    candidate = db.query(Candidate).filter(Candidate.email == email).first()
    if candidate is None:
        raise credentials_exception
    return candidate

def get_current_admin(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate admin credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        role: str = payload.get("role")
        if role != "admin":
            raise credentials_exception
    except jwt.PyJWTError as exc:
        raise credentials_exception from exc
    return payload
