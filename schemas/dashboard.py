from pydantic import BaseModel
from typing import Dict, List, Optional
from datetime import date

class DashboardSummary(BaseModel):
    total_income: float
    total_expense: float
    net_balance: float
    category_totals: Dict[str, float]
    recent_transactions: List[dict]
