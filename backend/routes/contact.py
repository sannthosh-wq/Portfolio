from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

import crud
from database import get_db
from schemas import ContactCreate, ContactRead


router = APIRouter(tags=["contacts"])


@router.post("/contact", response_model=ContactRead, status_code=status.HTTP_201_CREATED)
async def submit_contact(contact: ContactCreate, db: Session = Depends(get_db)) -> ContactRead:
    return crud.create_contact(db, contact)


@router.get("/admin/contacts", response_model=list[ContactRead])
async def list_contacts(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=200),
    db: Session = Depends(get_db),
) -> list[ContactRead]:
    return crud.get_contacts(db, skip=skip, limit=limit)
