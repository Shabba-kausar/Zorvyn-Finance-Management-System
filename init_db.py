from database.session import SessionLocal, engine, Base
from models.user import User
from models.record import Record
from utils.security import get_password_hash
from datetime import date

def init_db():
    # Make sure tables are created (Drop existing tables to apply schema change)
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # 1. Create Initial admin
    admin_hashed = get_password_hash("admin123")
    admin = User(
        username="admin",
        email="admin@example.com",
        hashed_password=admin_hashed,
        role="Admin"
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)
    
    # 2. Create Initial Analyst
    analyst_hashed = get_password_hash("analyst123")
    analyst = User(
        username="analyst",
        email="analyst@example.com",
        hashed_password=analyst_hashed,
        role="Analyst"
    )
    db.add(analyst)
    db.commit()
    db.refresh(analyst)

    # 3. Create Sample Records
    sample_records = [
        Record(amount=5000.0, type="Income", category="Salary", date=date(2026, 4, 1), description="Monthly Salary", creator_id=admin.id),
        Record(amount=1200.0, type="Expense", category="Rent", date=date(2026, 4, 2), description="Apartment Rent", creator_id=analyst.id),
        Record(amount=150.0, type="Expense", category="Food", date=date(2026, 4, 3), description="Grocery Shopping", creator_id=analyst.id),
    ]
    db.add_all(sample_records)
    db.commit()

    print("Database Initialized Successfully!")
    print("Admin: user: admin, pass: admin123")
    print("Analyst: user: analyst, pass: analyst123")
    
    db.close()

if __name__ == "__main__":
    init_db()
