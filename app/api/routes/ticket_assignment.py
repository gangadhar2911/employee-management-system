from fastapi import APIRouter

router = APIRouter(
    prefix="/ticket-assignments",
    tags=["Ticket Assignments"]
)

@router.post("/")
def assign_ticket():
    return {"message": "Ticket Assigned"}

@router.get("/")
def get_assignments():
    return {"message": "Assignment List"}