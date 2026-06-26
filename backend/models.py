from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime

class ContactLead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    message = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)