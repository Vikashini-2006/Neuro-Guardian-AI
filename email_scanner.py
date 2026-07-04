print("✅ email_scanner.py loaded")

from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime

from routes.dashboard import stats
from routes.scan_history import scan_history

router = APIRouter()


class EmailRequest(BaseModel):
    email: str


@router.post("/scan-email")
def scan_email(request: EmailRequest):

    stats["emails_scanned"] += 1

    email = request.email.lower()

    status = "Safe Email"
    risk = 5

    if (
        "login" in email or
        "verify" in email or
        "free" in email or
        "bank" in email
    ):

        status = "Phishing Email"
        risk = 90

        stats["threats_detected"] += 1
        stats["blocked_threats"] += 1

    scan_history.append({
        "type": "Email",
        "target": "Email Content",
        "status": status,
        "risk": risk,
        "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    })

    return {
        "status": status,
        "risk": risk
    }