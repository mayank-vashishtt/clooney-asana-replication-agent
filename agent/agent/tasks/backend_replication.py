from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ..llm_client import LLMClient


@dataclass
class BackendReplicationTask:
    target: str
    pages: list[str]
    output_dir: Path
    llm: LLMClient

    def run(self) -> None:
        """Replicate backend API for the target application.

        High-level algorithm:
        1. Sample API responses for endpoints used by Home/Projects/Tasks.
        2. Feed samples into the LLM to infer a relational schema.
        3. Generate `schema.sql`, Pydantic models, and route skeletons.
        4. Align with FastAPI's OpenAPI docs to produce `api.yml`.

        The scaffold here only writes placeholder files at known locations.
        """

        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Ensure a top-level schema.sql exists in the backend folder rather than
        # inside backend/app, so it matches the assignment requirement.
        backend_root = self.output_dir.parents[1]
        schema_sql = backend_root / "schema.sql"
        if not schema_sql.exists():
            schema_sql.write_text("-- TODO: inferred schema for Asana-like backend\n")

        routes_dir = self.output_dir / "routes"
        routes_dir.mkdir(exist_ok=True)
        for page in self.pages:
            route_file = routes_dir / f"{page}.py"
            if route_file.exists():
                continue
            route_file.write_text(
                "from fastapi import APIRouter\n\n"
                "router = APIRouter()\n\n"
                f"@router.get('/{page}')\n"
                f"def get_{page}():\n"
                f"    return {{'message': 'TODO: {page} endpoint clone'}}\n"
            )

