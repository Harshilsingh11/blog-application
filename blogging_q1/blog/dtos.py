from typing import Optional
from pydantic import BaseModel, EmailStr
from datetime import date

class UserCreateSchema(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserSchema(BaseModel):
    id: int
    username: str
    email: EmailStr


class BlogCreateSchema(BaseModel):
    title: str
    content: str
    header_image: Optional[str] = None

class BlogSchema(BaseModel):
    id: int
    title: str
    content: str
    header_image: Optional[str] = None
    owner_id: int



class LoginSchema(BaseModel):
    username: str
    password: str
