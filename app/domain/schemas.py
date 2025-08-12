from pydantic import BaseModel

class ChatRequest(BaseModel):
    question: str
    space: str = "default"
    k: int | None = None

class ChatResponse(BaseModel):
    answer: str
    citations: list[dict] | None = None

class IngestResponse(BaseModel):
    ok: bool
    doc_id: str
    chunks: int
