# app/api/deps.py
from fastapi import Depends, Request
from app.core.config import settings
from app.services.ollama import OllamaClient
from app.services.embeddings import EmbeddingService
from app.services.vector_store import VectorStore
from app.services.chat_service import ChatService

def get_ollama() -> OllamaClient:
    return OllamaClient(settings.ollama_base_url)

def get_embeddings() -> EmbeddingService:
    return EmbeddingService(
        base_url=settings.ollama_base_url,
        model=settings.embedding_model,
        timeout=60,
        batch_size=4,
    )

def get_vector_store(req: Request) -> VectorStore:
    client = req.app.state.chroma_client
    return VectorStore(client, collection_name="kb_docs")

def get_chat_service(
    emb: EmbeddingService = Depends(get_embeddings),
    ollama: OllamaClient = Depends(get_ollama),
    vs: VectorStore = Depends(get_vector_store),
) -> ChatService:
    return ChatService(
        embed=emb.embed,
        generate=ollama.generate,
        vector_store=vs,
        top_k=settings.top_k,
    )
