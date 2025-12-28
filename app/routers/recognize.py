from fastapi import APIRouter, UploadFile, File, HTTPException


router = APIRouter(prefix="/recognize", tags=["recognize"])


@router.post("/")
async def recognize_song(file: UploadFile = File(...)):
    if not file.filename.endswith(('.mp3', '.wav', '.flac')):
        raise HTTPException(
            status_code=400, detail="Invalid file type. Only mp3, wav, and flac are allowed.")

    # Placeholder for actual recognition logic
    # In a real implementation, you would process the audio file,
    # extract its fingerprint, and compare it against the database.

    return {"filename": file.filename, "message": "Song recognized successfully.", "song": None}
