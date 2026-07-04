print("✅ threat_intelligence.py loaded")

from fastapi import APIRouter

router = APIRouter()


@router.get("/threat-intelligence")
def threat_intelligence():

    threats = [
        {
            "title": "New Phishing Campaign Detected",
            "severity": "High",
            "category": "Phishing"
        },
        {
            "title": "Ransomware Activity Increasing",
            "severity": "Medium",
            "category": "Malware"
        },
        {
            "title": "Critical Windows Vulnerability",
            "severity": "High",
            "category": "Vulnerability"
        },
        {
            "title": "Zero-Day Browser Exploit Alert",
            "severity": "Critical",
            "category": "Zero-Day"
        }
    ]

    return {
        "status": "Active",
        "total_alerts": len(threats),
        "threats": threats
    }