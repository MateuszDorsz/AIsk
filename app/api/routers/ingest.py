# app/api/routers/ingest.py
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException, Request
from app.services.chunker import simple_chunks
from app.api.deps import get_vector_store, get_embeddings
from app.domain.ingestResponse import IngestResponse
from uuid import uuid4

router = APIRouter(prefix="/ingest", tags=["ingest"])
MAX_CHUNKS = 4

@router.post("", response_model=IngestResponse)
async def ingest(
    request: Request,
    file: UploadFile = File(...),
    space: str = Form("default"),
    vs = Depends(get_vector_store),
    emb = Depends(get_embeddings),
):
    raw = (await file.read()).decode(errors="ignore")
    chunks = simple_chunks(raw)[:MAX_CHUNKS]
    if not chunks:
        raise HTTPException(status_code=400, detail="File is empty or could not be parsed.")

    embeddings = await emb.embed(chunks)
    doc_id, count = vs.upsert_chunks(space, file.filename, chunks, embeddings)

    rid = getattr(request.state, "request_id", str(uuid4()))  # fallback if no middleware
    return IngestResponse(ok=True, doc_id=doc_id, chunks=count, request_id=rid)
