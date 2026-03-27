import os
from fastapi import Request
from fastapi.responses import JSONResponse
from google.auth.transport import requests
from google.oauth2 import id_token
from app.app_utils.logger import get_logger

logger = get_logger(__name__)

async def verify_iap_middleware(request: Request, call_next):
    """
    FastAPI middleware to cryptographically verify the JWT injected by IAP.
    This guarantees that the request actually came through the IAP Load Balancer
    and extracts the user's identity.
    """
    # Allow CORS preflight requests
    if request.method == "OPTIONS":
        return await call_next(request)

    # Optional: Allow docs and health checks to be unauthenticated 
    # (though IAP might block them at the edge if not explicitly excluded in URL Maps)
    if request.url.path in ["/docs", "/redoc", "/openapi.json", "/health"]:
        return await call_next(request)

    iap_audience = os.environ.get("IAP_AUDIENCE")
    
    # Bypass for local development if audience isn't set.
    if not iap_audience:
        # In a real production scenario without IAP, you'd fail closed here.
        # But we want local `make local-backend` to still work.
        return await call_next(request)

    iap_jwt = request.headers.get("x-goog-iap-jwt-assertion")
    if not iap_jwt:
        logger.warning(f"Rejected request to {request.url.path}: Missing IAP header.")
        return JSONResponse(
            status_code=401, 
            content={"detail": "Missing x-goog-iap-jwt-assertion header. Are you accessing via IAP?"}
        )

    try:
        # Verify the signed JWT provided by IAP
        info = id_token.verify_token(
            iap_jwt,
            requests.Request(),
            audience=iap_audience,
            certs_url='https://www.gstatic.com/iap/verify/public_key'
        )
        
        # We can store the validated user in the request state for downstream routers
        request.state.user = info
        
    except Exception as e:
        logger.error(f"Invalid IAP token: {e}")
        return JSONResponse(status_code=403, content={"detail": f"Invalid IAP token: {e}"})

    response = await call_next(request)
    return response
