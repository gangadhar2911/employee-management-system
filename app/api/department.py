from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.department import Department

from app.schemas.department import (
    DepartmentCreate,
    DepartmentUpdate
)

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


@router.post("/")
def create_department(
    department: DepartmentCreate,
    db: Session = Depends(get_db)
):

    existing_department = db.query(
        Department
    ).filter(
        Department.name == department.name
    ).first()

    if existing_department:
        raise HTTPException(
            status_code=400,
            detail="Department already exists"
        )

    new_department = Department(
        name=department.name
    )

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return {
        "message": "Department Created Successfully",
        "data": new_department
    }


@router.get("/")
def get_departments(
    db: Session = Depends(get_db)
):
    return db.query(
        Department
    ).all()


@router.get("/{department_id}")
def get_department(
    department_id: int,
    db: Session = Depends(get_db)
):

    department = db.query(
        Department
    ).filter(
        Department.id == department_id
    ).first()

    if not department:
        raise HTTPException(
            status_code=404,
            detail="Department Not Found"
        )

    return department


@router.put("/{department_id}")
def update_department(
    department_id: int,
    department: DepartmentUpdate,
    db: Session = Depends(get_db)
):

    db_department = db.query(
        Department
    ).filter(
        Department.id == department_id
    ).first()

    if not db_department:
        raise HTTPException(
            status_code=404,
            detail="Department Not Found"
        )

    db_department.name = department.name

    db.commit()
    db.refresh(db_department)

    return {
        "message": "Department Updated Successfully"
    }


@router.delete("/{department_id}")
def delete_department(
    department_id: int,
    db: Session = Depends(get_db)
):

    department = db.query(
        Department
    ).filter(
        Department.id == department_id
    ).first()

    if not department:
        raise HTTPException(
            status_code=404,
            detail="Department Not Found"
        )

    db.delete(department)
    db.commit()

    return {
        "message": "Department Deleted Successfully"
    }