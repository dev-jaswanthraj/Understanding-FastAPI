from datetime import datetime
from config.elastic import es
from utils.chunking import chunk_text

INDEX_NAME = "knowledge_index"

def ingest_text(req):
    chunks = chunk_text(req.content)

    indexed_docs = 0

    for idx, chunk in enumerate(chunks):
        doc = {
            "doc_id": req.doc_id,
            "source_type": req.source_type,
            "title": req.title,
            "content": chunk,
            "chunk_id": idx,
            "metadata": req.metadata,
            "created_at": datetime.now()
        }

        es.index(
            index=INDEX_NAME,
            id=f"{req.doc_id}_{idx}",
            document=doc
        )

        indexed_docs += 1

    return {
        "message": "Document ingested successfully",
        "chunks_indexed": indexed_docs
    }
