from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str


class Project(BaseModel):
    id: int
    name: str
    created_at: datetime
    owner_id: int


class Task(BaseModel):
    id: int
    name: str
    completed: bool
    project_id: int
    assignee_id: Optional[int]
    due_at: Optional[datetime]


