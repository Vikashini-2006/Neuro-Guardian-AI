from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Neuro Guardian AI")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from dashboard import router as dashboard_router
from url_scanner import router as url_router
from email_scanner import router as email_router
from file_scanner import router as file_router
from scan_history import router as history_router
from password_checker import router as password_router
from intrusion_detection import router as intrusion_router
from simulation import router as simulation_router
from health_check import router as health_router
from usb_monitor import router as usb_router
from ai_chat import router as ai_router
from report import router as report_router



app = FastAPI(title="Neuro Guardian AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard_router)
app.include_router(url_router)
app.include_router(email_router)
app.include_router(file_router)
app.include_router(history_router)
app.include_router(password_router)
app.include_router(intrusion_router)
app.include_router(simulation_router)
app.include_router(health_router)
app.include_router(usb_router)
app.include_router(ai_router)
app.include_router(report_router)

@app.get("/")
def home():
    return {
        "message": "Neuro Guardian AI Backend Running 🚀"
    }
