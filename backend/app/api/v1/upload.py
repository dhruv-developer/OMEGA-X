from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from app.schemas.apk import APKUploadResponse
from app.services.apk.upload_service import apk_upload_service
from app.core.security import get_current_user

router = APIRouter()


@router.post("/upload", response_model=APKUploadResponse)
async def upload_apk(
    file: UploadFile = File(...),
    current_user: str = Depends(get_current_user)
):
    """
    Upload an APK file for analysis.
    """
    # Validate file extension
    if not file.filename.endswith('.apk'):
        raise HTTPException(status_code=400, detail="Only APK files are allowed")
    
    result = await apk_upload_service.save_apk(file)
    
    return APKUploadResponse(
        apk_id=result["apk_id"],
        sha256=result["sha256"],
        filename=result["filename"],
        status=result["status"],
        message=result["message"]
    )
