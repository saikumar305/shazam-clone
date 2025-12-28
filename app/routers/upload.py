from fastapi import APIRouter, Depends, UploadFile, File, HTTPException

from app.database import get_db
from sqlalchemy.orm import Session
from app.models import Song


router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("/")
async def upload_file(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.endswith(('.mp3', '.wav', '.flac')):
        raise HTTPException(
            status_code=400, detail="Invalid file type. Only mp3, wav, and flac are allowed.")

    song = db.query(Song).filter(Song.filename == file.filename).first()
    if song:
        raise HTTPException(
            status_code=400, detail="File with this name already exists.")

    new_song = Song(
        title=file.filename,
        artist="Unknown Artist",
        album="Unknown Album",
        duration=0.0,
        audio_file_path=f"uploads/{file.filename}"
    )
    new_song
    db.add(new_song)
    db.commit()
    db.refresh(new_song)

    file_location = f"uploads/{file.filename}"

    with open(file_location, "wb+") as file_object:
        file_object.write(await file.read())

    return {"filename": file.filename, "message": "File uploaded successfully."}
