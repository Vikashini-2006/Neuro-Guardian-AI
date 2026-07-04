from fastapi import APIRouter, UploadFile, File

from routes.dashboard import stats

router = APIRouter()


@router.post("/scan-file")
async def scan_file(file: UploadFile = File(...)):

    stats["files_scanned"] += 1

    filename = file.filename.lower()

    dangerous_extensions = [
        ".exe",
        ".bat",
        ".vbs",
        ".cmd",
        ".scr",
        ".js"
    ]

    status = "Safe"
    risk = 5

    for ext in dangerous_extensions:

        if filename.endswith(ext):

            status = "Malware Detected"
            risk = 95

            stats["threats_detected"] += 1
            stats["blocked_threats"] += 1
            stats["threat_level"] = "High"

            break

    return {
        "filename": filename,
        "status": status,
        "risk": risk
    }