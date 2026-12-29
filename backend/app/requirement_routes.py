
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Project, Requirement
from app.schemas import RequirementCreate, RequirementUpdate, RequirementResponse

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


# Create a requirement
@router.post(
    "/{project_id}/requirements/",
    response_model=RequirementResponse,
    status_code=status.HTTP_201_CREATED
)
def create_requirement(
    project_id: int,
    data: RequirementCreate,
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(Project.id == project_id).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    requirement = Requirement(
        project_id=project_id,
        title=data.title,
        description=data.description,
        priority=data.priority
    )

    db.add(requirement)
    db.commit()
    db.refresh(requirement)

    return requirement


# List requirements
@router.get(
    "/{project_id}/requirements/",
    response_model=list[RequirementResponse]
)
def list_requirements(
    project_id: int,
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(Project.id == project_id).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    return db.query(Requirement).filter(
        Requirement.project_id == project_id
    ).order_by(Requirement.id.desc()).all()


# Update a requirement
@router.patch(
    "/{project_id}/requirements/{requirement_id}",
    response_model=RequirementResponse
)
def update_requirement(
    project_id: int,
    requirement_id: int,
    data: RequirementUpdate,
    db: Session = Depends(get_db)
):
    requirement = db.query(Requirement).filter(
        Requirement.id == requirement_id,
        Requirement.project_id == project_id
    ).first()

    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")

    updates = data.model_dump(exclude_unset=True)

    for field, value in updates.items():
        setattr(requirement, field, value)

    db.commit()
    db.refresh(requirement)

    return requirement


# Delete a requirement
@router.delete(
    "/{project_id}/requirements/{requirement_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_requirement(
    project_id: int,
    requirement_id: int,
    db: Session = Depends(get_db)
):
    requirement = db.query(Requirement).filter(
        Requirement.id == requirement_id,
        Requirement.project_id == project_id
    ).first()

    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")

    db.delete(requirement)
    db.commit()

    return None
