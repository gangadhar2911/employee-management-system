from fastapi import APIRouter

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/")
def dashboard_summary():

    return {
        "employees": 100,
        "departments": 10,
        "projects": 20,
        "attendance_today": 85,
        "pending_leaves": 5,
        "open_tickets": 8,
        "products": 250,
        "suppliers": 15
    }


@router.get("/admin")
def admin_dashboard():

    return {
        "message": "Admin Dashboard",
        "users": 100,
        "roles": 5,
        "tickets": 20
    }


@router.get("/manager")
def manager_dashboard():

    return {
        "message": "Manager Dashboard",
        "team_members": 15,
        "projects": 8,
        "pending_tasks": 12
    }


@router.get("/employee")
def employee_dashboard():

    return {
        "message": "Employee Dashboard",
        "attendance": "Present",
        "leave_balance": 12,
        "assigned_tasks": 4
    }

