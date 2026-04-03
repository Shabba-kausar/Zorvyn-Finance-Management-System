from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from database.session import engine, Base
from routes import auth, users, records, dashboard

# Create database tables upon startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance Data Processing and Access Control System",
    description="Backend API for finance management with strictly defined role-based access control.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(records.router)
app.include_router(dashboard.router)

# Serve the static frontend files
import os
os.makedirs("static", exist_ok=True)
app.mount("/app", StaticFiles(directory="static", html=True), name="static")

@app.get("/", tags=["root"])
def root():
    return {"message": "Welcome to the Finance Data Processing API. Visit /docs for Swagger UI or /app for the Web Interface."}
