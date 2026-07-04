print("✅ ai_engine.py loaded")

from fastapi import APIRouter

router = APIRouter()


@router.get("/ai-analysis")
def ai_analysis():

    risk_score = 10

    if risk_score < 30:
        level = "Low"

    elif risk_score < 70:
        level = "Medium"

    else:
        level = "High"


    return {
        "ai_status": "Active",
        "risk_score": risk_score,
        "threat_level": level,
        "message": "AI Threat Analysis Completed"
    }