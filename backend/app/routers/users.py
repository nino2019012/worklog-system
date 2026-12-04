from app.schemas.user import UserCreate, UserPublic
from app.dependencies import SessionDep
from app.service.user_service import create_user


from fastapi import APIRouter, Depends


router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.post("/", response_model=UserPublic)
def signup(user: UserCreate, session: SessionDep):
    return create_user(user=user, session=session)

@router.get("/")
async def read_all_users():
    return get_db_all_users

@router.get("/{user_id}")
async def read_user(user_id: int):
    return get_db_user