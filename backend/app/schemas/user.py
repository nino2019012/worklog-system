from app.models import UserRole

from sqlmodel import SQLModel

class UserPublic(SQLModel):
    id: int
    name: str

class UserCreate(SQLModel):
    name: str
    phone_number: str
    password: str
    role: UserRole