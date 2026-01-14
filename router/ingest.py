from fastapi import APIRouter
from schemas.ingest import IngestTextRequest
from services.ingestion_service import ingest_text

router = APIRouter(prefix="/ingest", tags=["Ingestion"])

@router.post("/text")
def ingest_text_api(req: IngestTextRequest):
    return ingest_text(req)
