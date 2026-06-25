from fastapi import APIRouter
from app.core.redis import redis_client

router = APIRouter(
    prefix="/redis",
    tags=["Redis"]
)

@router.get("/set")
def set_cache():

    redis_client.set(
        "message",
        "Redis Working"
    )

    return {
        "status": True
    }


@router.get("/get")
def get_cache():

    data = redis_client.get(
        "message"
    )

    return {
        "message": data
    }