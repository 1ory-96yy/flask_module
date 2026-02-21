from fastapi import FastAPI
from app.db import init_db
from app.routers import projects, tasks, auth

app = FastAPI(title="Incident & Task Management")


@app.on_event("startup")
async def on_startup():
    await init_db()


app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
