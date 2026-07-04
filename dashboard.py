from fastapi import APIRouter

router = APIRouter()

stats = {
    "urls_scanned": 0,
    "emails_scanned": 0,
    "files_scanned": 0,
    "devices_monitored": 1,

    "threats_detected": 0,
    "blocked_threats": 0,

    "threat_level": "Low",
    "security_score": 100,
    "ai_status": "🟢 Monitoring"
}
def update_threat():

    stats["threats_detected"] += 1
    stats["blocked_threats"] += 1

    stats["security_score"] = max(
        100 - (stats["threats_detected"] * 5),
        0
    )

    if stats["threats_detected"] == 0:
        stats["threat_level"] = "Low"
        stats["ai_status"] = "🟢 Monitoring"

    elif stats["threats_detected"] <= 3:
        stats["threat_level"] = "Medium"
        stats["ai_status"] = "🟡 Detecting Threats"

    else:
        stats["threat_level"] = "High"
        stats["ai_status"] = "🔴 High Alert"


@router.get("/stats")
def get_stats():

    # Security Score
    stats["security_score"] = max(
        100 - (stats["threats_detected"] * 5),
        0
    )

    # Threat Level
    if stats["threats_detected"] == 0:
        stats["threat_level"] = "Low"
    elif stats["threats_detected"] <= 3:
        stats["threat_level"] = "Medium"
    else:
        stats["threat_level"] = "High"

    # AI Status
    if stats["threats_detected"] == 0:
        stats["ai_status"] = "🟢 Monitoring"
    elif stats["threats_detected"] <= 3:
        stats["ai_status"] = "🟡 Detecting Threats"
    else:
        stats["ai_status"] = "🔴 High Alert"

    return stats