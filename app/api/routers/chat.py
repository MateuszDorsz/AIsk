from fastapi import APIRouter, Depends
from app.domain.schemas import ChatRequest, ChatResponse
from app.api.deps import get_chat_service

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
async def chat(req: ChatRequest, svc = Depends(get_chat_service)):
    result = await svc.chat(req.question, req.space, req.k)
    return ChatResponse(**result)
