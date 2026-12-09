from fastapi import FastAPI

from config import settings

print(settings.DATABASE_URL)

app = FastAPI(
    title="LMS Project",
    description="Learning management system Backend",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Welcome to LMS Backend"}


@app.get("/health")
def health_check():
    return {"message": "Backend is healthy"}


