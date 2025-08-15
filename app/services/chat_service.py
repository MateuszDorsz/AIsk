from typing import Any

def build_prompt(question: str, docs: list[dict], prompt_id: str = "default", prompt_rev: int = 1) -> str:
    ctx = []
    for d in docs:
        meta = d["metadata"]
        tag = f"[{meta.get('source', 'doc')}#{meta.get('ordinal', 0)}]"
        ctx.append(f"{tag} {d['document']}")
    context = "\n\n".join(ctx)
    return (
        "You answer strictly using the context. If not in context, say you don't know.\n"
        "After each claim, include its source tag like [file#chunk].\n\n"
        f"Question: {question}\n\nContext:\n{context}\n\nAnswer:"
    )

class ChatService:
    def __init__(self, embed, generate, vector_store, top_k: int):
        self._embed = embed
        self._generate = generate
        self._vs = vector_store
        self._top_k = top_k

    async def chat(
        self,
        question: str,
        space: str = "default",
        k: int | None = None,
        *,
        prompt_id: str = "default",
        prompt_rev: int = 1,
        request_id: str
    ) -> dict[str, Any]:
        k = k or self._top_k
        qvec = (await self._embed([question]))[0]
        res = self._vs.query(qvec, k, space)

        docs = [
            {"id": res["ids"][0][i], "document": res["documents"][0][i], "metadata": res["metadatas"][0][i]}
            for i in range(len(res["ids"][0]))
        ]

        if not res["ids"] or not res["ids"][0]:
            return {
                "answer": "I don’t have context for that yet. Try ingesting more docs.",
                "citations": [],
                "usage": None,
                "prompt_id": prompt_id,
                "prompt_rev": prompt_rev,
                "request_id": request_id,
            }

        prompt = build_prompt(question, docs, prompt_id, prompt_rev)
        answer = await self._generate(prompt)

        citations = [
            {
                "id": d["id"],
                "source": d["metadata"].get("source"),
                "ordinal": d["metadata"].get("ordinal"),
                "snippet": d["document"][:200],
            }
            for d in docs
        ]

        return {
            "answer": answer,
            "citations": citations,
            "usage": None,
            "prompt_id": prompt_id,
            "prompt_rev": prompt_rev,
            "request_id": request_id,
        }
