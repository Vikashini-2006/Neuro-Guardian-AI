print("✅ analytics.py loaded")

from fastapi import APIRouter

router = APIRouter()


@router.get("/analytics")
def analytics():
    return {
        "system": "Neuro Guardian AI",
        "status": "Analytics Active"
    }