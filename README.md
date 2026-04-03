# Finance Data Processing and Access Control System

A complete backend project designed using Python and FastAPI. This project demonstrates clean RESTful API design, database modeling, business logic separation, and Strict Role-Based Access Control (RBAC).

## 🛠️ Technology Stack
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: SQLite3
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)
- **Authentication**: JWT (JSON Web Tokens) with `passlib` for bcrypt hashing

## 📂 Project Structure
```text
.
├── main.py                # App entry terminal, mounts all routers
├── init_db.py             # Script to initialize DB and insert the first Admin user
├── requirements.txt       # Project dependencies
├── database/
│   └── session.py         # SQLAlchemy engine and session logic
├── models/
│   ├── user.py            # User database model
│   └── record.py          # Financial record database model
├── schemas/
│   ├── user.py            # Pydantic schemas for users
│   ├── record.py          # Pydantic schemas for records
│   ├── dashboard.py       # Pydantic schemas for analytics
│   └── token.py           # Pydantic schemas for JWT
├── routes/
│   ├── auth.py            # Login API endpoint
│   ├── users.py           # User management API endpoints
│   ├── records.py         # Financial records API endpoints
│   └── dashboard.py       # Analytics dashboard API endpoints
└── utils/
    ├── security.py        # Password hashing and JWT helpers
    └── dependencies.py    # Request dependencies for Auth & Role checks
```

## 🔐 Access Control Strategy (RBAC Implementation)
We use FastAPI's `Depends` system to implement access control cleanly. 
1. `get_current_user`: Decodes the passed JWT token, verifies validity, and loads the User object form DB.
2. `RoleChecker`: A dependency class instantiated with allowed roles (e.g. `["Admin", "Analyst"]`). It checks if `user.role` is in the allowed list, returning HTTP `403 Forbidden` if denied.

**Permissions:**
- **Viewer**: Read-only (`GET /records`)
- **Analyst**: View + Analytics (`GET /records`, `GET /dashboard/summary`)
- **Admin**: Full access. Can create/edit/delete users and create/edit/delete records.

## 🚀 Setup Steps
### 1. Create a Virtual Environment and Install Dependencies
```cmd
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Initialize Database
Since user creation is restricted to `Admin` only, we need an initial admin to boot the system:
```cmd
python init_db.py
```
*(This generates an admin user `admin` / `admin123`)*

### 3. Start the Server
```cmd
uvicorn main:app --reload
```

The application runs at `http://127.0.0.1:8000`. You can visit the auto-generated **Swagger UI** at `http://127.0.0.1:8000/docs`.

## 📜 Assumptions & Trade-offs
- Standardizing the currency type is omitted for simplicity (amounts are float).
- In a production environment, `SECRET_KEY` should be securely loaded from env variables.
- We implement soft-delete for user inactivation (`is_active = False`) and hard delete for financial records (via `DELETE` API).
