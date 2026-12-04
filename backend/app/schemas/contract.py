from datetime import datetime

from sqlmodel import SQLModel


class ContractPublic(SQLModel):
    id: int
    created_at: datetime
    hourly_wage: int
    store_id: int
    worker_id: int

class ContractCreate(SQLModel):
    hourly_wage: int
    # store_id는 router의 경로에서 가져온다
    worker_id: int
    # created_at은 서버에서 결정

class ContractUpdate(SQLModel):
    hourly_wage: int | None = None