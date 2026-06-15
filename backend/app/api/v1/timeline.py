from fastapi import APIRouter, Depends, HTTPException
from app.database.mongodb import mongodb
from app.core.security import get_current_user

router = APIRouter()


@router.get("/timeline/{apk_id}")
async def get_timeline(
    apk_id: str,
    current_user: str = Depends(get_current_user)
):
    """
    Get fraud timeline for an APK.
    """
    db = mongodb.get_database()
    timeline = await db.timelines.find_one({"apk_id": apk_id})
    
    if not timeline:
        raise HTTPException(status_code=404, detail="Timeline not found")
    
    timeline["id"] = str(timeline["_id"])
    del timeline["_id"]
    
    return timeline
