# Step by step process of creating backend

## 1. uv init lms-backend --app --no-package --python 3.12 -> creates a new fastapi file

## 2. uv venv -> creates the virtual environment

## 3. uv add fastapi "uvicorn[standard]" pydantic-settings

## 4. write the fastapi code in main.py and execute uv run uvicorn main:app --reload

## 5. uv add --dev ruff


<!-- github workflow, ci, cd, aws configuration, redis, mongodb, kafka, docker, docker-compose -->