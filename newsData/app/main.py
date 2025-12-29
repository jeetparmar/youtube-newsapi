from fastapi import FastAPI
from app.api.v1.router import api_router
from app.services.scheduler import start_scheduler

app = FastAPI(title="News Aggregator")

app.include_router(api_router, prefix="/api/v1")

# start_scheduler()
