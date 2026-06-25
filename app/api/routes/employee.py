from fastapi import (
    APIRouter,
    Depends,
    Query,
    HTTPException,
    Request
)

from sqlalchemy.orm import Session
from sqlalchemy import asc, desc

from app.core.database import get_db
from app.core.rate_limiter import limiter

from app.models.employee import Employee

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# ==================================================
# GET ALL EMPLOYEES
# ==================================================

@router.get("/")
@limiter.limit("30/minute")
def get_employees(
    request: Request,
    db: Session = Depends(get_db)
):

    employees = db.query(Employee).filter(
        Employee.is_deleted == False
    ).all()

    return {
        "status": True,
        "count": len(employees),
        "data": employees
    }


# ==================================================
# GET EMPLOYEE BY ID
# ==================================================

@router.get("/{employee_id}")
def get_employee_by_id(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == employee_id,
        Employee.is_deleted == False
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "status": True,
        "data": employee
    }


# ==================================================
# SEARCH + FILTER + PAGINATION
# ==================================================

@router.get("/search/")
def search_employees(
    search: str | None = None,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1),
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db)
):

    query = db.query(Employee).filter(
        Employee.is_deleted == False
    )

    if search:

        if hasattr(Employee, "full_name"):

            query = query.filter(
                Employee.full_name.ilike(
                    f"%{search}%"
                )
            )

    if hasattr(Employee, sort_by):

        column = getattr(
            Employee,
            sort_by
        )

        if order.lower() == "desc":
            query = query.order_by(
                desc(column)
            )
        else:
            query = query.order_by(
                asc(column)
            )

    total_records = query.count()

    employees = (
        query
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )

    return {
        "status": True,
        "total_records": total_records,
        "page": page,
        "size": size,
        "data": employees
    }


# ==================================================
# SOFT DELETE EMPLOYEE
# ==================================================

@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == employee_id,
        Employee.is_deleted == False
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.is_deleted = True

    db.commit()
    db.refresh(employee)

    return {
        "status": True,
        "message": "Employee soft deleted successfully"
    }


# ==================================================
# RESTORE EMPLOYEE
# ==================================================

@router.put("/restore/{employee_id}")
def restore_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.is_deleted = False

    db.commit()
    db.refresh(employee)

    return {
        "status": True,
        "message": "Employee restored successfully"
    }


# ==================================================
# GET DELETED EMPLOYEES
# ==================================================

@router.get("/deleted/list")
def get_deleted_employees(
    db: Session = Depends(get_db)
):

    employees = db.query(Employee).filter(
        Employee.is_deleted == True
    ).all()

    return {
        "status": True,
        "count": len(employees),
        "data": employees
    }