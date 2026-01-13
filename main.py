from fastapi import FastAPI
from test_endpoints import sync_vs_async
from middleware.rate_limit import TokenRateLimitMiddleware

app = FastAPI(
    title = "Understanding FastAPI",
    description = "A simple FastAPI application to demonstrate basic setup.",
    version = "1.0.0"
)

# Middleware
app.add_middleware(TokenRateLimitMiddleware)

app.include_router(sync_vs_async.router, prefix="", tags = ['test'])


@app.get("/")
async def read_root():
    return {"message": "Welcome to the FastAPI application!"}

