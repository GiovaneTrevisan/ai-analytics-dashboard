from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database.init_db import create_tables
from app.api.endpoints import router as api_router
from app.automation.scheduler import start_scheduler
import logging

# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup actions
    logger.info("Starting up AI Analytics Dashboard Backend...")
    logger.info("Initializing Database...")
    create_tables()
    logger.info("Starting Automation Scheduler...")
    start_scheduler()
    yield
    # Shutdown actions
    logger.info("Shutting down AI Analytics Dashboard Backend...")

app = FastAPI(
    title="AI Analytics Dashboard API",
    description="Backend API for data collection, processing, and AI insights",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(api_router, prefix="/api/v1", tags=["Data"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Analytics Dashboard API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
