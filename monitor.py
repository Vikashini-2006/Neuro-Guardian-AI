print("✅ monitor.py loaded")

from fastapi import APIRouter

router = APIRouter()

# Dashboard Counters
urls_scanned = 0
emails_scanned = 0
files_scanned = 0
devices_monitored = 1
threats_detected = 0
blocked_threats = 0


@router.get("/stats")
def get_stats():

    return {

        "urls_scanned": urls_scanned,

        "emails_scanned": emails_scanned,

        "files_scanned": files_scanned,

        "devices_monitored": devices_monitored,

        "threats_detected": threats_detected,

        "blocked_threats": blocked_threats

    }