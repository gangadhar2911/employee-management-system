from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.project import Project
from app.models.employee import Employee
from app.models.project_task import ProjectTask

from app.schemas.project_task import (
    ProjectTaskCreate,
    ProjectTaskUpdate
)

router = APIRouter(
    prefix="/project-tasks",
    tags=["Project Tasks"]
)


@router.post("/")
def create_task(
    task: ProjectTaskCreate,
    db: Session = Depends(get_db)
):

    project = db.query(Project).filter(
        Project.id == task.project_id
    ).first()

    if not project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    employee = db.query(Employee).filter(
        Employee.id == task.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    new_task = ProjectTask(
        **task.model_dump()
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {
        "status": True,
        "message": "Task assigned successfully",
        "data": new_task
    }


@router.get("/")
def get_tasks(
    db: Session = Depends(get_db)
):
    return db.query(ProjectTask).all()


@router.get("/{task_id}")
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(ProjectTask).filter(
        ProjectTask.id == task_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.get("/employee/{employee_id}")
def employee_tasks(
    employee_id: int,
    db: Session = Depends(get_db)
):

    return db.query(ProjectTask).filter(
        ProjectTask.employee_id == employee_id
    ).all()


@router.put("/{task_id}")
def update_task(
    task_id: int,
    task_data: ProjectTaskUpdate,
    db: Session = Depends(get_db)
):

    task = db.query(ProjectTask).filter(
        ProjectTask.id == task_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    for key, value in task_data.model_dump().items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return {
        "status": True,
        "message": "Task updated successfully",
        "data": task
    }


@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(ProjectTask).filter(
        ProjectTask.id == task_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return {
        "status": True,
        "message": "Task deleted successfully"
    }

@router.put("/start/{task_id}")
def start_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(ProjectTask).filter(
        ProjectTask.id == task_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.status = "In Progress"

    db.commit()
    db.refresh(task)

    return {
        "status": True,
        "message": "Task started successfully",
        "task_status": task.status
    }

@router.put("/complete/{task_id}")
def complete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(ProjectTask).filter(
        ProjectTask.id == task_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.status = "Completed"

    db.commit()
    db.refresh(task)

    return {
        "status": True,
        "message": "Task completed successfully",
        "task_status": task.status
    }

@router.put("/cancel/{task_id}")
def cancel_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(ProjectTask).filter(
        ProjectTask.id == task_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.status = "Cancelled"

    db.commit()
    db.refresh(task)

    return {
        "status": True,
        "message": "Task cancelled successfully",
        "task_status": task.status
    }