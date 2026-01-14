import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi.responses import JSONResponse

# In memory token store
TENANT_TOKENS = {}
MAX_TOKENS = 50
WINDOW_SECONDS = 60

class TokenRateLimitMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):
        tenant_id = request.headers.get("X-Tenant-ID")
        print(f"Tenant ID : {tenant_id}")

        # If no tenant, block
        if not tenant_id:
            return JSONResponse(
                status_code=400,
                content={"error": "X-Tenant-ID header missing"}
            )

        now = time.time()

        # Initialize tenant bucket
        if tenant_id not in TENANT_TOKENS:
            TENANT_TOKENS[tenant_id] = {
                "tokens": MAX_TOKENS,
                "last_reset": now
            }
        
        bucket = TENANT_TOKENS[tenant_id]

        # Reset tokens after time window
        if now - bucket['last_reset'] > WINDOW_SECONDS:
            bucket["tokens"] = MAX_TOKENS
            bucket["last_reset"] = now

        # No token lef -> Block
        if bucket['tokens'] <= 0:
            return JSONResponse(
                status_code=429,
                content={"error": "Rate limit exceeded"}
            )
        
        # Consume token
        bucket["tokens"] -= 1
        print(f"Token Remaining : {bucket["tokens"]}")
        return await call_next(request)