from fastapi import APIRouter

router = APIRouter(prefix="/echo", tags=["debug"])

@router.post("")
async def echo(data: dict = {}):
    return {"ok": True, "received": data}
