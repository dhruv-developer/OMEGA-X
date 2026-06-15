from fastapi import APIRouter
from .upload import router as upload_router
from .analysis import router as analysis_router
from .reports import router as reports_router
from .timeline import router as timeline_router
from .dna import router as dna_router
from .campaign import router as campaign_router
from .risk import router as risk_router
from .auth import router as auth_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["Authentication"])
api_router.include_router(upload_router, prefix="/apk", tags=["APK Upload"])
api_router.include_router(analysis_router, prefix="/apk", tags=["Analysis"])
api_router.include_router(reports_router, prefix="/apk", tags=["Reports"])
api_router.include_router(timeline_router, prefix="/apk", tags=["Timeline"])
api_router.include_router(dna_router, prefix="/apk", tags=["Fraud DNA"])
api_router.include_router(campaign_router, prefix="/apk", tags=["Campaigns"])
api_router.include_router(risk_router, prefix="/apk", tags=["Risk"])
