from fastapi import APIRouter

router = APIRouter(
    prefix="/token",
    tags=["Token"]
)


@router.post("/refresh")
def refresh_token():
    return {
        "message": "Refresh Token Generated Successfully"
    }