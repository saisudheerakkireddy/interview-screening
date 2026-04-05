from pydantic import BaseModel, EmailStr
from typing import Optional

class CandidateRegister(BaseModel):
    name: str
    email: EmailStr

class CandidateLogin(BaseModel):
    user_id: str
    password: str

class OTPVerify(BaseModel):
    email: EmailStr
    otp_code: str

class Token(BaseModel):
    access_token: str
    token_type: str
