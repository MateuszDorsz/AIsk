from fastapi import FastAPI
from app.core.lifecycle import lifespan
from app.api.routers import health, ingest, chat, echo

app = FastAPI(title="KB Backend", lifespan=lifespan)

app.include_router(health.router)
app.include_router(ingest.router)
app.include_router(chat.router)
app.include_router(echo.router)
