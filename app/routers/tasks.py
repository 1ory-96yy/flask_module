from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from .. import schemas, crud
from ..db import get_db
from ..deps import get_current_user

router = APIRouter()


@router.post("/", response_model=schemas.TaskRead)
async def create_task(payload: schemas.TaskCreate, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    task = await crud.create_task(db, payload.title, payload.description, payload.priority, payload.project_id)
    await crud.create_audit(db, actor_id=user.id, action="create_task", details=f"task:{task.id}")
    return task


@router.get("/{task_id}", response_model=schemas.TaskRead)
async def read_task(task_id: int, db: AsyncSession = Depends(get_db)):
    task = await crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    return task


@router.get("/", response_model=list[schemas.TaskRead])
async def list_tasks(status: str | None = Query(None), priority: str | None = Query(None), assignee_id: int | None = Query(None), db: AsyncSession = Depends(get_db)):
    return await crud.list_tasks(db, status=status, priority=priority, assignee_id=assignee_id)


@router.post("/{task_id}/status")
async def change_status(task_id: int, status: str, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    task = await crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    task = await crud.update_task_status(db, task, status)
    await crud.create_audit(db, actor_id=user.id, action="change_status", details=f"task:{task.id},status:{status}")
    return task


@router.post("/{task_id}/assign")
async def assign(task_id: int, assignee_id: int, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    task = await crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    task = await crud.assign_task(db, task, assignee_id)
    await crud.create_audit(db, actor_id=user.id, action="assign_task", details=f"task:{task.id},assignee:{assignee_id}")
    return task


@router.delete("/{task_id}")
async def delete_task(task_id: int, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    task = await crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    await crud.soft_delete_task(db, task)
    await crud.create_audit(db, actor_id=user.id, action="delete_task", details=f"task:{task.id}")
    return {"ok": True}
