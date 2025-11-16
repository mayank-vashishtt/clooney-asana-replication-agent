from __future__ import annotations

from typing import List, Optional

from fastapi import APIRouter, Query

from ..models import Project


router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("/", response_model=List[Project])
def list_projects(q: Optional[str] = Query(default=None, description="Search query")) -> list[Project]:
    """List projects, optionally filtered by a simple search query.

    In a full implementation this would query the database and support
    pagination, sorting, and filters similar to Asana.
    """

    sample_project = Project(id=1, name="Sample Project", created_at="2024-01-01T00:00:00Z", owner_id=1)  # type: ignore[arg-type]
    return [sample_project]


