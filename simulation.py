from fastapi import APIRouter
from routes.dashboard import stats
import random

router = APIRouter()

@router.post("/start-simulation")
def start_simulation():

    stats["threats_detected"] += 1
    stats["blocked_threats"] += 1
    stats["urls_scanned"] += 1

    score = max(0, stats["security_score"] - random.randint(2,5))
    stats["security_score"] = score

    if stats["threats_detected"] >= 5:
        stats["threat_level"] = "High"
    elif stats["threats_detected"] >= 2:
        stats["threat_level"] = "Medium"
    else:
        stats["threat_level"] = "Low"

    stats["ai_status"] = "Threat Blocked"

    return {
        "message":"Simulation Completed",
        "stats":stats
    }