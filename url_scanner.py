from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime


from routes.dashboard import stats
from routes.scan_history import scan_history


router = APIRouter()


class URLRequest(BaseModel):
    url: str


@router.post("/scan-url")
def scan_url(request: URLRequest):

    stats["urls_scanned"] += 1

    url = request.url.lower()

    status = "Safe"
    risk = 5

    if "login" in url or "free" in url or "verify" in url:

        status = "Malicious"
        risk = 95

        stats["threats_detected"] += 1
        stats["blocked_threats"] += 1

    scan_history.append({
        "type": "URL",
        "target": request.url,
        "status": status,
        "risk": risk,
        "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    })

    return {
        "status": status,
        "risk": risk
    }