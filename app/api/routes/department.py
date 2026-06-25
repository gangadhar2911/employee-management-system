from fastapi import APIRouter

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)

@router.post("/")
def create_department():
    return {"message": "Department created"}

@router.get("/")
def get_departments():
    return {"message": "Department list"}