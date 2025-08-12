import httpx
from fastapi import HTTPException
from app.core.config import settings

class OllamaClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    async def health(self) -> bool:
        try:
            async with httpx.AsyncClient(timeout=2) as client:
                r = await client.get(f"{self.base_url}/api/tags")
                r.raise_for_status()
            return True
        except Exception:
            return False

    async def generate(self, prompt: str) -> str:
        payload = {
            "model": settings.chat_model.split("ollama:", 1)[-1],
            "prompt": prompt,
            "stream": False,
        }
        async with httpx.AsyncClient(timeout=120) as client:
            r = await client.post(f"{self.base_url}/api/generate", json=payload)
            r.raise_for_status()
            return r.json()["response"]
