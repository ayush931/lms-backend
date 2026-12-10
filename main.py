from fastapi import FastAPI

from config import settings

from app.routes.health import router as health_router

app = FastAPI(
    title=settings.APP_NAME,
    description="Learning management system Backend",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(health_router, prefix=settings.API_PREFIX)


@app.get(f"{settings.API_PREFIX}/")
def root():
    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "version": settings.APP_VERSION,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.APP_ENV == "development",
    )
