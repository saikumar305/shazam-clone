from fastapi import APIRouter, UploadFile, Form
from app.utils.file_utils import save_temp_file
from app.services.ingestion_service import ingest_song

router = APIRouter()


@router.post("/ingest")
async def ingest(
    file: UploadFile,
    title: str = Form(...),
    artist: str = Form(None)
):
    path = await save_temp_file(file)

    song_id = ingest_song(
        audio_path=path,
        title=title,
        artist=artist
    )

    return {
        "status": "INGESTED",
        "song_id": song_id
    }
