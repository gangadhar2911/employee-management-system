from fastapi import APIRouter, HTTPException
from app.core.redis import redis_client

router = APIRouter(
    prefix="/refresh-token",
    tags=["Refresh Token"]
)


@router.post("/")
def refresh_token(token: str):

    stored_token = redis_client.get(token)

    if not stored_token:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )

    return {
        "status": True,
        "message": "Refresh token valid"
    }