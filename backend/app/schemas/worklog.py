from datetime import datetime

from sqlmodel import SQLModel

class WorklogPublic(SQLModel):
    id: int
    contract_id: int
    check_in: datetime
    check_out: datetime | None

class WorklogCreate(SQLModel):
    #서버에서 시간기입
    pass

class WorklogUpdate(SQLModel):
    check_in: datetime | None = None
    check_out: datetime | None = None