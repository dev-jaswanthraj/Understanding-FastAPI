from fastapi import APIRouter
import asyncio, time

router = APIRouter(
    prefix= "/test",
    tags=['test']
)

# FastAPI app  →  Router  →  Endpoints
# Request → Middleware → Router → Endpoint

@router.get("/async")
async def async_endpoint():
    await asyncio.sleep(5)
    return {"type":"Async"}

@router.get("/sync")
async def sync_endpoint():
    time.sleep(5)
    return {"type": "Sync"}