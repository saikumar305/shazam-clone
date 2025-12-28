from sqlalchemy import Column, String, DateTime, Float
from app.database import Base
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

import uuid


class Song(Base):
    __tablename__ = "songs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, index=True, nullable=False)
    artist = Column(String, index=True, nullable=False)
    album = Column(String, nullable=True)
    duration = Column(Float, nullable=True)
    audio_file_path = Column(String, nullable=False)
    uploaded_at = Column(DateTime, nullable=False, server_default=func.now())
