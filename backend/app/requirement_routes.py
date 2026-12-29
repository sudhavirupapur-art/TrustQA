
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Project, Requirement

router = APIRouter(
    prefix="/api/v1/projects",
    tags=["Requirements"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/{project_id}/requirements/", status_code=201)
def create_requirement(
    project_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(
        Project.id == project_id
    ).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if not data.get("title") or not data.get("description"):
        raise HTTPException(
            status_code=422,
            detail="Title and description are required"
        )

    requirement = Requirement(
        project_id=project_id,
        title=data["title"],
        description=data["description"],
        priority=data.get("priority", "medium")
    )

    db.add(requirement)
    db.commit()
    db.refresh(requirement)

    return requirement

@router.get("/{project_id}/requirements/")
def list_requirements(
    project_id: int,
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(
        Project.id == project_id
    ).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    return db.query(Requirement).filter(
        Requirement.project_id == project_id
    ).all()