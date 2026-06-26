from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from schemas.contact import ContactCreate, ContactResponse
from crud.contact import create_contact, get_contacts

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/contact", response_model=ContactResponse)
def contact(
    form: ContactCreate,
    db: Session = Depends(get_db)
):
    return create_contact(db, form)

@router.get("/contact", response_model=list[ContactResponse])
def read_contacts(db: Session = Depends(get_db)):
    return get_contacts(db)