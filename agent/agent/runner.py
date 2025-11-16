from __future__ import annotations

from pathlib import Path

from .config import load_config
from .llm_client import LLMClient, LLMConfig
from .tasks.backend_replication import BackendReplicationTask
from .tasks.frontend_replication import FrontendReplicationTask
from .tasks.visual_testing import VisualTestingTask


def run_agent(target: str | None = None, pages: str | None = None, mode: str | None = None) -> None:
    config = load_config(target=target, pages=pages, mode=mode)

    llm_client = LLMClient(LLMConfig(api_key=config.openai_api_key, model=config.openai_model))

    repo_root = Path(__file__).resolve().parents[2]
    frontend_pages_dir = repo_root / "frontend" / "app"
    backend_output_dir = repo_root / "backend"
    report_path = repo_root / "data" / "visual_report.json"

    if config.mode in {"frontend", "both"}:
        frontend_task = FrontendReplicationTask(
            target_base_url=config.target_base_url,
            pages=config.pages,
            output_dir=frontend_pages_dir,
            llm=llm_client,
        )
        frontend_task.run()

    if config.mode in {"backend", "both"}:
        backend_task = BackendReplicationTask(
            target=config.target,
            pages=config.pages,
            output_dir=backend_output_dir / "app",
            llm=llm_client,
        )
        backend_task.run()

    visual_task = VisualTestingTask(
        frontend_base_url="http://localhost:3000",
        target_base_url=config.target_base_url,
        pages=config.pages,
        report_path=report_path,
    )
    visual_task.run()


