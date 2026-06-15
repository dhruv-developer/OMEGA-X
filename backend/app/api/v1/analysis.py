from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from bson import ObjectId
from app.schemas.apk import AnalysisRequest, AnalysisResponse, APKResponse
from app.models.apk import AnalysisStatus
from app.database.mongodb import mongodb
from app.services.static_analysis.static_analyzer import static_analyzer
from app.services.dynamic_analysis.dynamic_analyzer import dynamic_analyzer
from app.services.fraud.fraud_intent_engine import fraud_intent_engine
from app.services.fraud.fraud_dna_engine import fraud_dna_engine
from app.services.campaigns.campaign_attribution import campaign_attribution_engine
from app.services.fraud.banking_simulator import banking_simulator
from app.services.risk.risk_forecast_engine import risk_forecast_engine
from app.services.timeline.timeline_engine import timeline_engine
from app.services.graph.graph_engine import graph_engine
from app.agents.coordinator import agent_coordinator
from app.services.reporting.report_generator import report_generator
from app.core.security import get_current_user
from datetime import datetime

router = APIRouter()


@router.post("/analyze", response_model=AnalysisResponse)
async def start_analysis(
    request: AnalysisRequest,
    background_tasks: BackgroundTasks,
    current_user: str = Depends(get_current_user)
):
    """
    Start APK analysis pipeline.
    """
    db = mongodb.get_database()
    
    # Check if APK exists
    apk = await db.apks.find_one({"_id": ObjectId(request.apk_id)})
    if not apk:
        raise HTTPException(status_code=404, detail="APK not found")
    
    # Check if already analyzed
    if apk["status"] == AnalysisStatus.COMPLETED:
        return AnalysisResponse(
            job_id=request.apk_id,
            apk_id=request.apk_id,
            status=AnalysisStatus.COMPLETED,
            message="Analysis already completed"
        )
    
    # Update status to processing
    await db.apks.update_one(
        {"_id": ObjectId(request.apk_id)},
        {"$set": {"status": AnalysisStatus.PROCESSING}}
    )
    
    # Start analysis in background
    background_tasks.add_task(run_analysis_pipeline, request.apk_id, apk["file_path"])
    
    return AnalysisResponse(
        job_id=request.apk_id,
        apk_id=request.apk_id,
        status=AnalysisStatus.PROCESSING,
        message="Analysis started"
    )


async def run_analysis_pipeline(apk_id: str, apk_path: str):
    """
    Run the complete analysis pipeline.
    """
    db = mongodb.get_database()
    
    try:
        # Step 1: Static Analysis
        static_result = await static_analyzer.analyze(apk_path)
        await db.static_analysis.insert_one({
            "apk_id": apk_id,
            **static_result,
            "analysis_time": datetime.utcnow()
        })
        
        # Step 2: Dynamic Analysis
        dynamic_result = await dynamic_analyzer.analyze(apk_path, apk_id)
        await db.dynamic_analysis.insert_one({
            "apk_id": apk_id,
            **dynamic_result
        })
        
        # Step 3: Fraud Intent Detection
        fraud_intent_result = await fraud_intent_engine.predict_intent(static_result, dynamic_result)
        
        # Step 4: Fraud DNA Generation
        fraud_dna_result = fraud_dna_engine.generate_fraud_dna(static_result, dynamic_result, {})
        await db.fraud_dna.insert_one({
            "apk_id": apk_id,
            **fraud_dna_result
        })
        
        # Step 5: Campaign Attribution
        campaign_result = await campaign_attribution_engine.attribute_to_campaign(
            fraud_dna_result["fraud_dna"],
            static_result,
            dynamic_result
        )
        
        # Step 6: Banking Fraud Simulation
        simulation_result = await banking_simulator.simulate_fraud(
            static_result,
            dynamic_result,
            fraud_intent_result["intent"]
        )
        
        # Step 7: Risk Forecasting
        risk_forecast_result = await risk_forecast_engine.forecast_risk(
            fraud_intent_result["intent"],
            simulation_result,
            static_result,
            dynamic_result
        )
        await db.risk_forecasts.insert_one({
            "apk_id": apk_id,
            **risk_forecast_result
        })
        
        # Step 8: Timeline Reconstruction
        timeline_result = await timeline_engine.reconstruct_timeline(dynamic_result)
        await db.timelines.insert_one({
            "apk_id": apk_id,
            **timeline_result
        })
        
        # Step 9: Behavior Graph
        graph_result = await graph_engine.create_behavior_graph(apk_id, static_result, dynamic_result)
        await db.behavior_graphs.insert_one({
            "apk_id": apk_id,
            **graph_result
        })
        
        # Step 10: Multi-Agent AI Analysis
        analysis_data = {
            "static_analysis": static_result,
            "dynamic_analysis": dynamic_result,
            "fraud_intent": fraud_intent_result,
            "fraud_dna": fraud_dna_result,
            "campaign_attribution": campaign_result,
            "simulation_results": simulation_result,
            "risk_forecast": risk_forecast_result,
            "timeline": timeline_result,
            "generated_at": datetime.utcnow()
        }
        
        agent_results = await agent_coordinator.coordinate_analysis(analysis_data)
        
        # Step 11: Report Generation
        report_result = await report_generator.generate_report(analysis_data, "executive")
        await db.reports.insert_one({
            "apk_id": apk_id,
            **report_result
        })
        
        # Update APK with final results
        await db.apks.update_one(
            {"_id": ObjectId(apk_id)},
            {
                "$set": {
                    "status": AnalysisStatus.COMPLETED,
                    "risk_score": risk_forecast_result["risk_score"],
                    "risk_level": risk_forecast_result["risk_level"],
                    "fraud_intent": fraud_intent_result["intent"],
                    "fraud_dna": fraud_dna_result["fraud_dna"],
                    "campaign_id": campaign_result.get("campaign_id"),
                    "completed_at": datetime.utcnow()
                }
            }
        )
        
    except Exception as e:
        print(f"Analysis pipeline error: {e}")
        await db.apks.update_one(
            {"_id": ObjectId(apk_id)},
            {
                "$set": {
                    "status": AnalysisStatus.FAILED,
                    "error_message": str(e)
                }
            }
        )


@router.get("/status/{apk_id}", response_model=APKResponse)
async def get_analysis_status(
    apk_id: str,
    current_user: str = Depends(get_current_user)
):
    """
    Get analysis status for an APK.
    """
    db = mongodb.get_database()
    apk = await db.apks.find_one({"_id": ObjectId(apk_id)})
    
    if not apk:
        raise HTTPException(status_code=404, detail="APK not found")
    
    return APKResponse(
        id=str(apk["_id"]),
        sha256=apk["sha256"],
        filename=apk["filename"],
        upload_time=apk["upload_time"],
        file_size=apk["file_size"],
        status=apk["status"],
        risk_score=apk.get("risk_score", 0.0),
        risk_level=apk.get("risk_level", "low"),
        fraud_intent=apk.get("fraud_intent"),
        fraud_dna=apk.get("fraud_dna"),
        campaign_id=apk.get("campaign_id")
    )
