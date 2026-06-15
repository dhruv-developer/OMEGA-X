from fastapi import APIRouter, Depends, HTTPException
from app.database.mongodb import mongodb
from app.core.security import get_current_user

router = APIRouter()


@router.get("/report/{apk_id}")
async def get_report(
    apk_id: str,
    report_type: str = "executive",
    current_user: str = Depends(get_current_user)
):
    """
    Get analysis report for an APK.
    """
    db = mongodb.get_database()
    
    if report_type == "executive":
        report = await db.reports.find_one({"apk_id": apk_id, "report_type": "executive"})
    elif report_type == "technical":
        report = await db.reports.find_one({"apk_id": apk_id, "report_type": "technical"})
    elif report_type == "soc":
        report = await db.reports.find_one({"apk_id": apk_id, "report_type": "soc"})
    elif report_type == "fraud":
        report = await db.reports.find_one({"apk_id": apk_id, "report_type": "fraud"})
    else:
        raise HTTPException(status_code=400, detail="Invalid report type")
    
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    
    report["id"] = str(report["_id"])
    del report["_id"]
    
    return report
