from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from sqlalchemy.exc import NoResultFound

from . import models


async def create_user(db: AsyncSession, username: str, hashed_password: str, role: str = "employee") -> models.User:
    user = models.User(username=username, hashed_password=hashed_password, role=role)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def get_user_by_username(db: AsyncSession, username: str):
    q = await db.execute(select(models.User).where(models.User.username == username))
    return q.scalars().first()


async def create_project(db: AsyncSession, name: str, description: str):
    project = models.Project(name=name, description=description)
    db.add(project)
    await db.commit()
    await db.refresh(project)
    return project


async def get_project(db: AsyncSession, project_id: int):
    q = await db.execute(select(models.Project).where(models.Project.id == project_id, models.Project.is_deleted == False))
    return q.scalars().first()


async def list_projects(db: AsyncSession, skip: int = 0, limit: int = 100):
    q = await db.execute(select(models.Project).where(models.Project.is_deleted == False).offset(skip).limit(limit))
    return q.scalars().all()


async def create_task(db: AsyncSession, title: str, description: str, priority: str, project_id: int = None):
    task = models.Task(title=title, description=description, priority=priority, project_id=project_id)
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


async def get_task(db: AsyncSession, task_id: int):
    q = await db.execute(select(models.Task).where(models.Task.id == task_id, models.Task.is_deleted == False))
    return q.scalars().first()


async def list_tasks(db: AsyncSession, status: str = None, priority: str = None, assignee_id: int = None, skip: int = 0, limit: int = 100):
    q = select(models.Task).where(models.Task.is_deleted == False)
    if status:
        q = q.where(models.Task.status == status)
    if priority:
        q = q.where(models.Task.priority == priority)
    if assignee_id:
        q = q.where(models.Task.assignee_id == assignee_id)
    q = q.offset(skip).limit(limit)
    res = await db.execute(q)
    return res.scalars().all()


async def update_task_status(db: AsyncSession, task: models.Task, status: str):
    task.status = status
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


async def assign_task(db: AsyncSession, task: models.Task, user_id: int):
    task.assignee_id = user_id
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


async def soft_delete_project(db: AsyncSession, project: models.Project):
    project.is_deleted = True
    db.add(project)
    await db.commit()
    return project


async def soft_delete_task(db: AsyncSession, task: models.Task):
    task.is_deleted = True
    db.add(task)
    await db.commit()
    return task


async def create_audit(db: AsyncSession, actor_id: int, action: str, details: str = ""):
    entry = models.AuditLog(actor_id=actor_id, action=action, details=details)
    db.add(entry)
    await db.commit()
    await db.refresh(entry)
    return entry
