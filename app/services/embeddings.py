import httpx
from fastapi import HTTPException

class EmbeddingService:
    def __init__(self, base_url: str, model: str, timeout: int = 60, batch_size: int = 4):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout
        self.batch_size = batch_size

    async def _ensure_model(self):
        try:
            async with httpx.AsyncClient(timeout=5) as client:
                r = await client.get(f"{self.base_url}/api/tags")
                r.raise_for_status()
                names = [m.get("name") for m in (r.json().get("models") or [])]
                if self.model not in names:
                    raise HTTPException(
                        status_code=503,
                        detail=f"Model '{self.model}' not installed. Run: ollama pull {self.model}"
                    )
        except Exception as e:
            raise HTTPException(status_code=503, detail=f"Ollama not reachable: {e}")

    async def embed(self, texts: list[str]) -> list[list[float]]:
        await self._ensure_model()
        out: list[list[float]] = []
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            for i in range(0, len(texts), self.batch_size):
                batch = texts[i:i+self.batch_size]
                try:
                    resp = await client.post(
                        f"{self.base_url}/api/embed",
                        json={"model": self.model, "input": batch},
                    )
                    resp.raise_for_status()
                    data = resp.json()
                    embs = data.get("embeddings") or data.get("data")
                    out.extend(embs)
                except httpx.TimeoutException:
                    raise HTTPException(status_code=504, detail="Embedding timed out (model busy/downloading). Try again.")
                except Exception as e:
                    raise HTTPException(status_code=502, detail=f"Embedding failed: {e}")
        return out
