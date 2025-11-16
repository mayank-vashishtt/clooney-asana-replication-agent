from __future__ import annotations

from fastapi import APIRouter


router = APIRouter(prefix="/home", tags=["home"])


@router.get("/summary")
def get_home_summary() -> dict:
    """Return a simple home summary payload.

    In a fuller implementation this would aggregate projects, tasks,
    and user-specific stats. For the assignment, we keep the shape
    Asana-like but with mocked data.
    """

    return {
        "recent_projects": [],
        "my_tasks_overview": {"today": 0, "upcoming": 0, "overdue": 0},
    }


