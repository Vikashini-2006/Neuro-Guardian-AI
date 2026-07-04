print("✅ security_recommendation.py loaded")

from fastapi import APIRouter

router = APIRouter()


@router.get("/security-recommendation/{level}")
def security_recommendation(level: str):

    level = level.lower()

    recommendations = {
        "low": [
            "Keep your antivirus updated.",
            "Enable automatic software updates.",
            "Use strong and unique passwords."
        ],

        "medium": [
            "Enable Two-Factor Authentication (2FA).",
            "Avoid clicking suspicious links.",
            "Review recent account activity.",
            "Change passwords for important accounts."
        ],

        "high": [
            "Disconnect the affected device from the network.",
            "Run a full malware scan immediately.",
            "Change all critical passwords.",
            "Contact your system administrator.",
            "Restore data only from trusted backups."
        ]
    }

    return {
        "threat_level": level,
        "recommendations": recommendations.get(
            level,
            ["No recommendations available."]
        )
    }