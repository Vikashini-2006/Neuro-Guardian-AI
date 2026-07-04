from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.dashboard import router as dashboard_router
from routes.url_scanner import router as url_router
from routes.email_scanner import router as email_router
from routes.file_scanner import router as file_router
from routes.scan_history import router as history_router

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

@app.get("/")
def home():
    return {
        "message": "Neuro Guardian AI Backend Running 🚀"
    }