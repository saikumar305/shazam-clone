from sqlalchemy import Column, Integer, String, ForeignKey, BigInteger
from sqlalchemy.dialects.postgresql import UUID

from app.database import Base


class Fingerprint(Base):
    __tablename__ = "fingerprints"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    song_id = Column(UUID(as_uuid=True), ForeignKey(
        "songs.id"), nullable=False)
    hash = Column(String, index=True, nullable=False)
    offset = Column(BigInteger, nullable=False)
