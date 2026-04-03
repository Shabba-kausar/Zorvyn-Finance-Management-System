from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database.session import get_db
from models.record import Record
from schemas.dashboard import DashboardSummary
from models.user import User
from utils.dependencies import RoleChecker

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

# Admin and Analyst only
analytics_access = RoleChecker(["Admin", "Analyst"])

@router.get("/summary", response_model=DashboardSummary)
def get_dashboard_summary(db: Session = Depends(get_db), current_user: User = Depends(analytics_access)):
    # Total Income
    income_records = db.query(func.sum(Record.amount)).filter(Record.type == "Income").scalar()
    total_income = income_records or 0.0

    # Total Expense
    expense_records = db.query(func.sum(Record.amount)).filter(Record.type == "Expense").scalar()
    total_expense = expense_records or 0.0

    # Net Balance
    net_balance = total_income - total_expense

    # Category totals
    category_query = db.query(Record.category, func.sum(Record.amount)).group_by(Record.category).all()
    category_totals = {cat: float(amt) for cat, amt in category_query}

    # Recent transactions (last 5)
    recent_transactions_query = db.query(Record).order_by(Record.date.desc()).limit(5).all()
    recent_transactions = [
        {
            "id": r.id, 
            "amount": r.amount, 
            "type": r.type, 
            "category": r.category, 
            "date": r.date, 
            "description": r.description
        } for r in recent_transactions_query
    ]

    return DashboardSummary(
        total_income=total_income,
        total_expense=total_expense,
        net_balance=net_balance,
        category_totals=category_totals,
        recent_transactions=recent_transactions
    )
