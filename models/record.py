from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from database.session import Base

class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    type = Column(String(20), nullable=False) # Income, Expense
    category = Column(String(50), index=True, nullable=False)
    date = Column(Date, nullable=False, index=True)
    description = Column(String, nullable=True)
    creator_id = Column(Integer, ForeignKey("users.id"), nullable=True) # ID of user who created

    # Ownership relationship
    creator = relationship("User", backref="records")
