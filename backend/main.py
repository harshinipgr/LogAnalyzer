from fastapi import FastAPI

from app.api import health, logs
from app.config import settings

app = FastAPI(title=settings.app_name)

app.include_router(health.router)
app.include_router(logs.router, prefix="/api/v1")