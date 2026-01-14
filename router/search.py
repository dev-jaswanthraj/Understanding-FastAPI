from fastapi import APIRouter
from schemas.search import SearchRequest
from services.search_service import keyword_search

router = APIRouter(prefix="/search", tags=["Search"])

@router.post("/")
def search(req: SearchRequest):
    return keyword_search(req)
