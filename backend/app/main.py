from fastapi import FastAPI
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

from backend.app.api.auth import router as auth_router
from backend.app.api.users import router as users_router
from backend.app.api.security_events import router as security_events_router
from backend.app.api.incidents import router as incidents_router
from backend.app.api.ai_assistant import router as ai_assistant_router

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "CyberSentinel AI")
DATABASE_URL = os.getenv("DATABASE_URL")

app = FastAPI(
    title=APP_NAME,
    description="Autonomous Cybersecurity Threat Detection Platform",
    version="1.0.0"
)

# Register authentication routes
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(security_events_router)
app.include_router(incidents_router)
app.include_router(ai_assistant_router)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)


@app.get("/")
def home():
    return {
        "message": "Welcome to CyberSentinel AI",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "application": APP_NAME,
        "status": "Healthy"
    }


@app.get("/db-health")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "database": "MySQL",
            "status": "Connected",
            "message": "Database connection successful"
        }

    except Exception as error:
        return {
            "database": "MySQL",
            "status": "Connection Failed",
            "error": str(error)
        }