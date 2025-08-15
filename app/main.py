from fastapi import FastAPI
from app.api.middleware.request_id import RequestIdMiddleware
from app.core.lifecycle import lifespan
from app.api.routers import health, ingest, chat, echo

app = FastAPI(title="KB Backend", lifespan=lifespan)

app.add_middleware(RequestIdMiddleware)

app.include_router(health.router)
app.include_router(ingest.router)
app.include_router(chat.router)
app.include_router(echo.router)
