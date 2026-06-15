import hashlib
import os
from bson import ObjectId
import shutil
from datetime import datetime
from typing import Optional
from fastapi import UploadFile, HTTPException
from app.core.config import settings
from app.database.mongodb import mongodb


class APKUploadService:
    def __init__(self):
        self.upload_dir = settings.UPLOAD_DIR
        os.makedirs(self.upload_dir, exist_ok=True)

    async def save_apk(self, file: UploadFile) -> dict:
        # Validate file size
        file_size = 0
        sha256_hash = hashlib.sha256()
        
        # Read file and calculate hash
        content = await file.read()
        file_size = len(content)
        sha256_hash.update(content)
        sha256 = sha256_hash.hexdigest()
        
        # Validate file size
        if file_size > settings.MAX_UPLOAD_SIZE:
            raise HTTPException(status_code=400, detail="File too large")
        
        # Save file
        file_path = os.path.join(self.upload_dir, f"{sha256}.apk")
        with open(file_path, "wb") as f:
            f.write(content)
        
        # Check if APK already exists
        db = mongodb.get_database()
        existing_apk = await db.apks.find_one({"sha256": sha256})
        
        if existing_apk:
            return {
                "apk_id": str(existing_apk["_id"]),
                "sha256": sha256,
                "filename": file.filename,
                "status": existing_apk["status"],
                "message": "APK already exists",
                "existing": True
            }
        
        # Create APK record
        apk_doc = {
            "sha256": sha256,
            "filename": file.filename,
            "upload_time": datetime.utcnow(),
            "file_size": file_size,
            "status": "pending",
            "risk_score": 0.0,
            "risk_level": "low",
            "file_path": file_path
        }
        
        result = await db.apks.insert_one(apk_doc)
        
        return {
            "apk_id": str(result.inserted_id),
            "sha256": sha256,
            "filename": file.filename,
            "status": "pending",
            "message": "APK uploaded successfully",
            "existing": False
        }

    async def get_apk(self, apk_id: str) -> Optional[dict]:
        db = mongodb.get_database()
        apk = await db.apks.find_one({"_id": ObjectId(apk_id)})
        if apk:
            apk["id"] = str(apk["_id"])
            del apk["_id"]
        return apk


apk_upload_service = APKUploadService()
