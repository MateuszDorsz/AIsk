from uuid import uuid4
from fastapi import APIRouter, Depends, Request
from app.domain.chatRequest import ChatRequest
from app.domain.chatResponse import ChatResponse
from app.api.deps import get_chat_service

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
async def chat(req: ChatRequest, svc = Depends(get_chat_service), request: Request = None):
    result = await svc.chat(
        req.question,
        req.space,
        req.top_k,
        prompt_id=req.prompt_id,
        prompt_rev=req.prompt_rev,
        request_id=getattr(request.state, "request_id", str(uuid4()))  # safely get from middleware
    )
    return ChatResponse(**result)
