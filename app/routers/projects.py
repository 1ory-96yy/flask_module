from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from .. import schemas, crud
from ..db import get_db
from ..deps import get_current_user

router = APIRouter()


@router.post("/", response_model=schemas.ProjectRead)
async def create_project(payload: schemas.ProjectCreate, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    proj = await crud.create_project(db, payload.name, payload.description)
    await crud.create_audit(db, actor_id=user.id, action="create_project", details=f"project:{proj.id}")
    return proj


@router.get("/{project_id}", response_model=schemas.ProjectRead)
async def read_project(project_id: int, db: AsyncSession = Depends(get_db)):
    proj = await crud.get_project(db, project_id)
    if not proj:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    return proj


@router.get("/", response_model=list[schemas.ProjectRead])
async def list_projects(db: AsyncSession = Depends(get_db)):
    return await crud.list_projects(db)


@router.delete("/{project_id}")
async def delete_project(project_id: int, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    proj = await crud.get_project(db, project_id)
    if not proj:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    await crud.soft_delete_project(db, proj)
    await crud.create_audit(db, actor_id=user.id, action="delete_project", details=f"project:{project_id}")
    return {"ok": True}
