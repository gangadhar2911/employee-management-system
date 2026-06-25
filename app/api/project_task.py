from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.project_task import ProjectTask

from app.schemas.project_task import ProjectTaskCreate

router = APIRouter(
    prefix="/project-tasks",
    tags=["Project Tasks"]
)


@router.post("/")
def assign_task(
    task: ProjectTaskCreate,
    db: Session = Depends(get_db)
):

    new_task = ProjectTask(
        project_id=task.project_id,
        employee_id=task.employee_id,
        task_name=task.task_name
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@router.get("/")
def get_tasks(
    db: Session = Depends(get_db)
):
    return db.query(ProjectTask).all()