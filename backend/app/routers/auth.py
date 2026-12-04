from fastapi import APIRouter

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

@router.post("/")
def register_user(phone_number: str, password: str):
    pass