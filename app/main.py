from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.connection import get_db

app = FastAPI(
    title="Student Review System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Student Review System API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "UP"
    }


@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):

    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "UP",
            "database": "MySQL",
            "connection": "Successful"
        }

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        ) from exc