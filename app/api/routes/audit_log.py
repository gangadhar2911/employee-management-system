from fastapi import APIRouter

router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"]
)

audit_logs = []


@router.post("/")
def create_log(
    user_id: int,
    action: str,
    module: str
):

    log = {
        "id": len(audit_logs) + 1,
        "user_id": user_id,
        "action": action,
        "module": module
    }

    audit_logs.append(log)

    return log


@router.get("/")
def get_logs():
    return audit_logs