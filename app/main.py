import sys
import asyncio

from fastapi import FastAPI
from app.api.routes import router


if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(
        asyncio.WindowsProactorEventLoopPolicy()
    )


app = FastAPI(
    title="Company Research Assistant",
    version="1.0.0",
    description="AI-powered Company Research Assistant"
)


app.include_router(router)


@app.get("/")
async def root():
    return {
        "status": "running",
        "message": "Company Research Assistant API"
    }