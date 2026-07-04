print("✅ network_monitor.py loaded")

from fastapi import APIRouter

router = APIRouter()


@router.get("/network-status")
def network_status():
    return {
        "status": "Monitoring Active",
        "devices_monitored": 1,
        "threat_level": "Low"
    }
