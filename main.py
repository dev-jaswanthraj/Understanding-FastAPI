from fastapi import FastAPI
from test_endpoints import sync_vs_async
from middleware.rate_limit import TokenRateLimitMiddleware
from router import (
    health,
    ingest,
    search
)

app = FastAPI(
    title = "Understanding FastAPI",
    description = "A simple FastAPI application to demonstrate basic setup.",
    version = "1.0.0"
)

# Middleware
app.add_middleware(TokenRateLimitMiddleware)

app.include_router(sync_vs_async.router, tags = ['test'])
app.include_router(health.router, tags=['health'] )
app.include_router(ingest.router, tags=['ingest'])
app.include_router(search.router, tags=['search'])

@app.get("/")
async def read_root():
    return {"message": "Welcome to the FastAPI application!"}

