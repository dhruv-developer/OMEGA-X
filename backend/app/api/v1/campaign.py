from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId
from app.database.mongodb import mongodb
from app.core.security import get_current_user

router = APIRouter()


@router.get("/campaign/{apk_id}")
async def get_campaign_attribution(
    apk_id: str,
    current_user: str = Depends(get_current_user)
):
    """
    Get campaign attribution for an APK.
    """
    db = mongodb.get_database()
    apk = await db.apks.find_one({"_id": ObjectId(apk_id)})
    
    if not apk:
        raise HTTPException(status_code=404, detail="APK not found")
    
    campaign_id = apk.get("campaign_id")
    if not campaign_id:
        return {"campaign": None, "message": "No campaign attribution found"}
    
    campaign = await db.campaigns.find_one({"_id": ObjectId(campaign_id)})
    
    if not campaign:
        return {"campaign": None, "message": "Campaign not found"}
    
    campaign["id"] = str(campaign["_id"])
    del campaign["_id"]
    
    return campaign
