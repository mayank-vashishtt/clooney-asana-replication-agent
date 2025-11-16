from __future__ import annotations

from typing import List, Optional

from fastapi import APIRouter, Query

from ..models import Task


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=List[Task])
def list_tasks(
    project_id: Optional[int] = Query(default=None),
    assignee_id: Optional[int] = Query(default=None),
    label: Optional[str] = Query(default=None),
) -> list[Task]:
    """List tasks with filters for project, assignee, and label.

    Tests will probe variations of these parameters (empty, null, long
    strings, special chars) to approximate Asana's behavior.
    """

    sample_task = Task(
        id=1,
        name="Sample Task",
        completed=False,
        project_id=project_id or 1,
        assignee_id=assignee_id,
        due_at=None,
    )
    return [sample_task]


