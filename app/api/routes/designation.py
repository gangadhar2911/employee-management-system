from fastapi import APIRouter

router = APIRouter(
    prefix="/designations",
    tags=["Designations"]
)

@router.post("/")
def create_designation():
    return {"message": "Designation created"}

@router.get("/")
def get_designations():
    return {"message": "Designation list"}