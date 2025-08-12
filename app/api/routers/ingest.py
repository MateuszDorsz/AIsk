from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from app.services.chunker import simple_chunks
from app.api.deps import get_vector_store, get_embeddings
from app.domain.schemas import IngestResponse

router = APIRouter(prefix="/ingest", tags=["ingest"])

MAX_CHUNKS = 4

@router.post("", response_model=IngestResponse)
async def ingest(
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
    return IngestResponse(ok=True, doc_id=doc_id, chunks=count)
