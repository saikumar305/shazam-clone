from fastapi import APIRouter
from app.db.repository import get_total_songs_count

router = APIRouter()


@router.get("/stats")
async def get_stats():
    total_songs = get_total_songs_count()

    return {
        "total_songs": total_songs
    }
