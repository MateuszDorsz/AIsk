from contextlib import asynccontextmanager
import chromadb
from app.core.config import settings

@asynccontextmanager
async def lifespan(app):
    chroma_client = chromadb.PersistentClient(path=settings.chroma_path)
    app.state.chroma_client = chroma_client
    yield
