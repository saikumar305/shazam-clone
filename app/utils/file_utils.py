import uuid
from pathlib import Path
from fastapi import UploadFile

TMP_DIR = Path("/tmp/uploads")
TMP_DIR.mkdir(parents=True, exist_ok=True)


async def save_temp_file(upload_file: UploadFile) -> str:
    """
    Save an uploaded file to a temporary directory and return the file path.
    """
    file_extension = Path(upload_file.filename).suffix
    temp_file_path = TMP_DIR / f"{uuid.uuid4()}{file_extension}"

    with open(temp_file_path, "wb+") as file_object:
        file_object.write(await upload_file.read())

    return str(temp_file_path)
