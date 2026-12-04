from sqlmodel import SQLModel
class StorePublic(SQLModel):
    id: int
    name: str
    owner_id: int

class StoreCreate(SQLModel):
    name: str
    # owner_id: int     => store을 만들 때 토큰에서 user_id를 넣음
    pass

class StoreUpdate(SQLModel):
    name: str | None = None