from fastapi import APIRouter, HTTPException, status
from sqlalchemy import text

from sqlalchemy.exc import SQLAlchemyError

from app.core.dependencies import DBSession

from app.schemas.response import ApiResponse

import logging

logger = logging.getLogger(__name__)


router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/", status_code=status.HTTP_200_OK, response_model=ApiResponse[dict])
def get_health():
    logger.info("Backend is healthy")
    return ApiResponse(message="Backend is healthy")


@router.get(
    "/database", status_code=status.HTTP_200_OK, response_model=ApiResponse[dict]
)
def database_health(db: DBSession):
    try:
        db.execute(text("SELECT 1"))

        return ApiResponse(message="Database is healthy")

    except SQLAlchemyError as exc:
        raise HTTPException(
            detail="Database connection failed",
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        ) from exc
