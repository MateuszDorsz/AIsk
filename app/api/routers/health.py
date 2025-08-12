from fastapi import APIRouter, Depends
from app.api.deps import get_ollama

router = APIRouter(tags=["health"])

@router.get("/")
async def root():
    return {"msg": "KB backend up"}

@router.get("/healthz")
async def health(ollama = Depends(get_ollama)):
    ok = await ollama.health()
    return {"ok": True, "ollama": ok}
