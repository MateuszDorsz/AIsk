import hashlib
from typing import Any
from chromadb import PersistentClient

class VectorStore:
    def __init__(self, client: PersistentClient, collection_name: str = "kb_docs"):
        self._collection = client.get_or_create_collection(name=collection_name)

    def upsert_chunks(self, space: str, filename: str, chunks: list[str], embeddings: list[list[float]]) -> tuple[str, int]:
        doc_id = hashlib.sha256((space + ":" + filename + ":" + str(sum(map(len, chunks)))).encode()).hexdigest()[:16]
        ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
        metas = [{"space": space, "source": filename, "ordinal": i} for i in range(len(chunks))]
        self._collection.add(documents=chunks, embeddings=embeddings, metadatas=metas, ids=ids)
        return doc_id, len(chunks)

    def query(self, qvec: list[float], k: int, space: str) -> dict[str, Any]:
        return self._collection.query(
            query_embeddings=[qvec],
            n_results=k,
            where={"space": space},
            include=["documents", "metadatas", "distances"],  # ← remove "ids"
        )
