from pydantic import BaseModel, EmailStr, constr
from typing import Optional

class UserCreate(BaseModel):
    username: constr(min_length=3)
    email: EmailStr
    password: constr(min_length=6)

class LoginSchema(BaseModel):
    username: constr(min_length=3)
    password: constr(min_length=6)

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
