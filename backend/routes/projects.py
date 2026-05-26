from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

import crud
from database import get_db
from schemas import ProjectCreate, ProjectRead, ProjectUpdate


router = APIRouter(tags=["projects"])


@router.get("/projects", response_model=list[ProjectRead])
async def list_projects(
    category: str | None = Query(default=None, min_length=2, max_length=100),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=200),
    db: Session = Depends(get_db),
) -> list[ProjectRead]:
    return crud.get_projects(db, category=category, skip=skip, limit=limit)


@router.post("/projects", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
async def add_project(project: ProjectCreate, db: Session = Depends(get_db)) -> ProjectRead:
    return crud.create_project(db, project)


@router.patch("/projects/{project_id}", response_model=ProjectRead)
async def edit_project(
    project_id: int,
    payload: ProjectUpdate,
    db: Session = Depends(get_db),
) -> ProjectRead:
    project = crud.update_project(db, project_id, payload)
    if project is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return project


@router.delete("/projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_project(project_id: int, db: Session = Depends(get_db)) -> None:
    deleted = crud.delete_project(db, project_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
