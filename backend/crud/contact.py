from sqlalchemy.orm import Session
from models import ContactLead
from schemas.contact import ContactCreate


def create_contact(db: Session, contact: ContactCreate):
    new_lead = ContactLead(
        name=contact.name,
        email=contact.email,
        message=contact.message,
    )

    db.add(new_lead)
    db.commit()
    db.refresh(new_lead)

    return new_lead

def get_contacts(db: Session):
    return db.query(ContactLead).all()