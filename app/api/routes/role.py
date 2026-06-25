from fastapi import APIRouter

router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)

@router.get("/")
def get_roles():
    return {"message": "Roles List"}

@router.post("/")
def create_role():
    return {"message": "Role Created"}

@router.put("/{role_id}")
def update_role(role_id: int):
    return {"message": f"Role {role_id} Updated"}

@router.delete("/{role_id}")
def delete_role(role_id: int):
    return {"message": f"Role {role_id} Deleted"}