from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

class RecordBase(BaseModel):
    amount: float = Field(gt=0, description="Amount must be greater than zero")
    type: str = Field(pattern="^(Income|Expense)$") # Must be Income or Expense
    category: str
    date: date
    description: Optional[str] = None

class RecordCreate(RecordBase):
    pass

class RecordUpdate(BaseModel):
    amount: Optional[float] = Field(None, gt=0)
    type: Optional[str] = Field(None, pattern="^(Income|Expense)$")
    category: Optional[str] = None
    date: Optional[date] = None
    description: Optional[str] = None

class Record(RecordBase):
    id: int
    creator_id: Optional[int] = None

    class Config:
        from_attributes = True
