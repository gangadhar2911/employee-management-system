from fastapi import APIRouter

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)

projects = []


@router.post("/")
def create_project(name: str, description: str):

    project = {
        "id": len(projects) + 1,
        "name": name,
        "description": description
    }

    projects.append(project)

    return project


@router.get("/")
def get_projects():
    return projects


@router.get("/{project_id}")
def get_project(project_id: int):

    for project in projects:
        if project["id"] == project_id:
            return project

    return {"message": "Project not found"}


@router.delete("/{project_id}")
def delete_project(project_id: int):

    return {
        "message": "Project deleted",
        "project_id": project_id
    }