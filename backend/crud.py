from sqlalchemy import Select, delete, func, select
from sqlalchemy.orm import Session

from models import Contact, Project
from schemas import ContactCreate, ProjectCreate, ProjectUpdate


def create_contact(db: Session, contact: ContactCreate) -> Contact:
    db_contact = Contact(**contact.model_dump())
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact


def get_contacts(db: Session, skip: int = 0, limit: int = 100) -> list[Contact]:
    statement = select(Contact).order_by(Contact.created_at.desc()).offset(skip).limit(limit)
    return list(db.scalars(statement).all())


def create_project(db: Session, project: ProjectCreate) -> Project:
    payload = project.model_dump()
    payload["live_url"] = str(payload["live_url"]) if payload.get("live_url") else None
    db_project = Project(**payload)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project


def build_project_query(category: str | None = None) -> Select[tuple[Project]]:
    statement = select(Project).order_by(Project.created_at.desc())
    if category:
        statement = statement.where(func.lower(Project.category) == category.lower())
    return statement


def get_projects(
    db: Session,
    category: str | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[Project]:
    statement = build_project_query(category).offset(skip).limit(limit)
    return list(db.scalars(statement).all())


def get_project(db: Session, project_id: int) -> Project | None:
    return db.get(Project, project_id)


def update_project(db: Session, project_id: int, payload: ProjectUpdate) -> Project | None:
    db_project = get_project(db, project_id)
    if db_project is None:
        return None

    update_data = payload.model_dump(exclude_unset=True)
    if "live_url" in update_data and update_data["live_url"] is not None:
        update_data["live_url"] = str(update_data["live_url"])

    for key, value in update_data.items():
        setattr(db_project, key, value)

    db.commit()
    db.refresh(db_project)
    return db_project


def delete_project(db: Session, project_id: int) -> bool:
    statement = delete(Project).where(Project.id == project_id)
    result = db.execute(statement)
    db.commit()
    return bool(result.rowcount)


def get_dashboard_stats(db: Session) -> dict:
    total_contacts = db.scalar(select(func.count()).select_from(Contact)) or 0
    total_projects = db.scalar(select(func.count()).select_from(Project)) or 0
    latest_contacts = get_contacts(db, limit=5)
    latest_projects = get_projects(db, limit=5)
    return {
        "total_contacts": total_contacts,
        "total_projects": total_projects,
        "latest_contacts": latest_contacts,
        "latest_projects": latest_projects,
    }
