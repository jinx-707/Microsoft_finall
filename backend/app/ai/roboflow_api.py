from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.ai.roboflow_detect import detect_all

router = APIRouter()

@router.post("/detect")
async def detect(file: UploadFile = File(...)):
    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    results = detect_all(file_path)

    os.remove(file_path)

    return {"detections": results}