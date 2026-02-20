from fastapi import FastAPI, UploadFile, File
import shutil
import os
from app.services.transcript_pipeline import process_meeting
from app.config import RECORDINGS_DIR

app = FastAPI()

os.makedirs(RECORDINGS_DIR, exist_ok=True)

# @app.post("/upload-meeting/")
# async def upload_meeting(file: UploadFile = File(...)):
#     file_path = os.path.join(RECORDINGS_DIR, file.filename)

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     transcript_path = process_meeting(file.filename)

#     return {
#         "message": "Transcription completed",
#         "transcript_file": transcript_path
#     }

@app.post("/upload-meeting/")
async def upload_meeting(file: UploadFile = File(...)):
    file_path = os.path.join(RECORDINGS_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = process_meeting(file.filename)

    return {
        "message": "Processing completed",
        "files": result
    }