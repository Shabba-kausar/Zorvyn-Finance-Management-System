from typing import List, Optional
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from database.session import get_db
from models.record import Record
from schemas.record import Record as RecordSchema, RecordCreate, RecordUpdate
from models.user import User
from utils.dependencies import RoleChecker

router = APIRouter(prefix="/records", tags=["records"])

# Access levels
allow_all = RoleChecker(["Admin", "Analyst", "Viewer"])
allow_write = RoleChecker(["Admin", "Analyst"])
allow_delete = RoleChecker(["Admin"])

@router.get("/", response_model=List[RecordSchema])
def read_records(
    skip: int = 0, 
    limit: int = 100, 
    type: Optional[str] = None,
    category: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db), 
    current_user: User = Depends(allow_all)
):
    query = db.query(Record)
    if type:
        query = query.filter(Record.type == type)
    if category:
        query = query.filter(Record.category == category)
    if start_date:
        query = query.filter(Record.date >= start_date)
    if end_date:
        query = query.filter(Record.date <= end_date)
        
    return query.offset(skip).limit(limit).all()

@router.get("/{record_id}", response_model=RecordSchema)
def read_record(record_id: int, db: Session = Depends(get_db), current_user: User = Depends(allow_all)):
    record = db.query(Record).filter(Record.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record

@router.post("/", response_model=RecordSchema, status_code=status.HTTP_201_CREATED)
def create_record(record: RecordCreate, db: Session = Depends(get_db), current_user: User = Depends(allow_write)):
    db_record = Record(**record.model_dump(), creator_id=current_user.id)
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.put("/{record_id}", response_model=RecordSchema)
def update_record(record_id: int, record_update: RecordUpdate, db: Session = Depends(get_db), current_user: User = Depends(allow_write)):
    db_record = db.query(Record).filter(Record.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")
        
    update_data = record_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_record, key, value)
        
    db.commit()
    db.refresh(db_record)
    return db_record

@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_record(record_id: int, db: Session = Depends(get_db), current_user: User = Depends(allow_delete)):
    db_record = db.query(Record).filter(Record.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")
        
    db.delete(db_record)
    db.commit()
    return None
