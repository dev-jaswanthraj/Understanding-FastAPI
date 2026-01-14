from config.elastic import es

INDEX_NAME = "knowledge_index"

def keyword_search(req):
    must_clause = {
        "match": {
            "content": req.query
        }
    }

    filters = []
    if req.source_type:
        filters.append({
            "term": {
                "source_type": req.source_type
            }
        })

    search_query = {
        "query": {
            "bool": {
                "must": must_clause,
                "filter": filters
            }
        },
        "size": req.size
    }

    res = es.search(index=INDEX_NAME, body=search_query)

    hits = []
    for hit in res["hits"]["hits"]:
        hits.append({
            "score": hit["_score"],
            "content": hit["_source"]["content"],
            "metadata": hit["_source"]["metadata"]
        })

    return hits
