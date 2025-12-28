from pydantic import BaseModel
from uuid import UUID


class SongCreate(BaseModel):
    title: str
    artist: str
    album: str | None = None


class SongRespone(SongCreate):
    id: UUID
