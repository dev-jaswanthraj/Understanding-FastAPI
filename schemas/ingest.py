from pydantic import BaseModel
from typing import Dict, Optional

# This locks your ingestion contract.
class IngestTextRequest(BaseModel):
    doc_id: str
    source_type: str
    title: str
    content: str
    metadata: Optional[Dict] = {}
