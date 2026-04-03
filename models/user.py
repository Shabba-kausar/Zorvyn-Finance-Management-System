from sqlalchemy import Column, Integer, String, Boolean
from database.session import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String(20), default="Viewer") # Roles: Viewer, Analyst, Admin
    is_active = Column(Boolean, default=True)
