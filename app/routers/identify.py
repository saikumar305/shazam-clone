from fastapi import APIRouter, UploadFile
from app.utils.file_utils import save_temp_file
from app.services.identify_service import identify_audio

router = APIRouter()


@router.post("/identify")
async def identify(file: UploadFile):
    print(f"\n{'='*60}")
    print(f"📥 RECEIVED IDENTIFY REQUEST")
    print(f"{'='*60}")
    print(f"File: {file.filename}")
    print(f"Content Type: {file.content_type}")

    path = await save_temp_file(file)
    print(f"✅ Saved temp file: {path}")

    print(f"\n🔍 Starting audio identification...")
    result = identify_audio(path)

    if not result:
        print(f"❌ NO MATCH FOUND")
        print(f"{'='*60}\n")
        return {"status": "NO_MATCH"}

    print(f"✅ MATCH FOUND!")
    print(f"   Song: {result['title']}")
    print(f"   Artist: {result.get('artist', 'Unknown')}")
    print(f"   Confidence: {result['confidence']*100:.1f}%")
    print(f"{'='*60}\n")
    return {
        "status": "MATCHED",
        "song_id": result["song_id"],
        "title": result["title"],
        "artist": result.get("artist"),
        "confidence": result["confidence"]
    }
