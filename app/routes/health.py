from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.db.database import get_db


router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/")
def get_health():
    return {"message": "Backend is healthy"}


@router.get("/database")
def database_health(db: Annotated[Session, Depends(get_db)]):
    try:
        db.execute(text("SELECT 1"))

        return {"status": "Healthy", "message": "Database is connected"}

    except SQLAlchemyError as exc:
        raise HTTPException(
            detail="Database connection failed",
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        ) from exc
