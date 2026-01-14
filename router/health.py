from fastapi import APIRouter
from config.elastic import es, check_connection

router = APIRouter()

@router.get("/health")
def health_check():
    return {
        "fastapi": "ok",
        "elasticsearch_connected": check_connection()
    }

@router.get("/es-info")
def es_info():
    return es.info()
