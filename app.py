from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.dashboard import router as dashboard_router
from routes.url_scanner import router as url_router
from routes.email_scanner import router as email_router
from routes.file_scanner import router as file_router
from routes.scan_history import router as history_router
from routes.password_checker import router as password_router
from routes.intrusion_detection import router as intrusion_router
from routes.simulation import router as simulation_router
from routes.health_check import router as health_router
from routes.usb_monitor import router as usb_router
from routes.ai_chat import router as ai_router
from routes.report import router as report_router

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