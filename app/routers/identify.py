from fastapi import APIRouter, UploadFile
from app.utils.file_utils import save_temp_file
from app.services.identify_service import identify_audio

router = APIRouter()


@router.post("/identify")
async def identify(file: UploadFile):
    path = await save_temp_file(file)

    result = identify_audio(path)

    if not result:
        return {"status": "NO_MATCH"}

    return {
        "status": "MATCHED",
        "song_id": result["song_id"],
        "confidence": result["confidence"]
    }
