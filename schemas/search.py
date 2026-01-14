from pydantic import BaseModel
from typing import Optional

class SearchRequest(BaseModel):
    query: str
    source_type: Optional[str] = None
    size: int = 5
