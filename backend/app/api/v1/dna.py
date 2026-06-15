from fastapi import APIRouter, Depends, HTTPException
from app.database.mongodb import mongodb
from app.core.security import get_current_user

router = APIRouter()


@router.get("/dna/{apk_id}")
async def get_fraud_dna(
    apk_id: str,
    current_user: str = Depends(get_current_user)
):
    """
    Get Fraud DNA for an APK.
    """
    db = mongodb.get_database()
    fraud_dna = await db.fraud_dna.find_one({"apk_id": apk_id})
    
    if not fraud_dna:
        raise HTTPException(status_code=404, detail="Fraud DNA not found")
    
    fraud_dna["id"] = str(fraud_dna["_id"])
    del fraud_dna["_id"]
    
    return fraud_dna
