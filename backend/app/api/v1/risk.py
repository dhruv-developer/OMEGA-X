from fastapi import APIRouter, Depends, HTTPException
from app.database.mongodb import mongodb
from app.core.security import get_current_user

router = APIRouter()


@router.get("/risk/{apk_id}")
async def get_risk_forecast(
    apk_id: str,
    current_user: str = Depends(get_current_user)
):
    """
    Get risk forecast for an APK.
    """
    db = mongodb.get_database()
    risk_forecast = await db.risk_forecasts.find_one({"apk_id": apk_id})
    
    if not risk_forecast:
        raise HTTPException(status_code=404, detail="Risk forecast not found")
    
    risk_forecast["id"] = str(risk_forecast["_id"])
    del risk_forecast["_id"]
    
    return risk_forecast
