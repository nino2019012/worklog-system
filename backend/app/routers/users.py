from app.schemas.user import UserCreate, UserPublic
from app.dependencies import SessionDep, get_current_active_user
from app.service.user_service import create_user
from app import models

from typing import Annotated

from fastapi import APIRouter, Depends


router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.post("/", response_model=UserPublic)
def signup(user: UserCreate, session: SessionDep):
    return create_user(user=user, session=session)

@router.get("/me", response_model=UserPublic)
def read_users_me(
    current_user: Annotated[models.User, Depends(get_current_active_user)]
):
    return current_user