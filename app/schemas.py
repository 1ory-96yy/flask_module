from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserCreate(BaseModel):
    username: str
    password: str
    role: Optional[str] = "employee"


class UserRead(BaseModel):
    id: int
    username: str
    role: str

    class Config:
        orm_mode = True


class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = ""


class ProjectRead(BaseModel):
    id: int
    name: str
    description: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    priority: Optional[str] = "normal"
    project_id: Optional[int]


class TaskRead(BaseModel):
    id: int
    title: str
    description: Optional[str]
    priority: str
    status: str
    assignee_id: Optional[int]
    project_id: Optional[int]
    created_at: datetime

    class Config:
        orm_mode = True
