from fastapi import APIRouter

router = APIRouter()

# Scan History
scan_history = []

@router.get("/history")
def get_history():
    return {
        "history": scan_history
    }