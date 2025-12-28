from pydantic import BaseModel
from uuid import UUID


class FingerprintCreate(BaseModel):
    song_id: UUID
    hash: str
    offset: int


class FingerprintResponse(FingerprintCreate):
    id: int

    class Config:
        orm_mode = True
