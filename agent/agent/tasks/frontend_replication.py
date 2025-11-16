from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from ..llm_client import LLMClient

logger = logging.getLogger("frontend_replication")


@dataclass
class FrontendReplicationTask:
    target_base_url: str
    pages: list[str]
    output_dir: Path
    llm: Optional[LLMClient] = None

    def run(self) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        self.output_dir = Path(self.output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        generated_log = repo_root / "data" / "generated_frontend.txt"
        generated_log.parent.mkdir(parents=True, exist_ok=True)

        for page in self.pages:
            logger.info("Processing page: %s", page)
            try:
                self._capture_target(page, repo_root)
            except Exception as e:
                logger.debug("Capture failed for %s: %s", page, e)

            try:
                self._scaffold_frontend_page(page)
                with generated_log.open("a", encoding="utf-8") as f:
                    f.write(f"Scaffolded page {page}\n")
            except Exception as e:
                logger.exception("Failed to scaffold page %s: %s", page, e)

        logger.info("Frontend replication finished. Wrote %s", generated_log)

    def _scaffold_frontend_page(self, page: str) -> None:
        page_file = self.output_dir / f"{page}.tsx"
        component_name = page.capitalize() + "Page"
        content = (
            "import React from 'react'\n\n"
            f"const {component_name} = () => {{\n"
            f"  return <div>Cloned placeholder for Asana {page} page</div>;\n"
            "};\n\n"
            f"export default {component_name};\n"
        )
        page_file.write_text(content, encoding="utf-8")
        logger.info("Wrote frontend file: %s", page_file)

    def _capture_target(self, page: str, repo_root: Path) -> None:
        try:
            from playwright.sync_api import sync_playwright
        except Exception:
            logger.debug("playwright not available; skipping capture for %s", page)
            return

        url_map = {
            "home": "/",
            "projects": "/0",
            "tasks": "/my_tasks",
        }
        path = url_map.get(page, "/")
        url = self.target_base_url.rstrip("/") + path

        targets_dir = repo_root / "data" / "targets" / page
        targets_dir.mkdir(parents=True, exist_ok=True)
        screenshot_path = targets_dir / "screenshot.png"

        storage = os.getenv("PLAYWRIGHT_STORAGE")
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context_args = {}
            if storage and Path(storage).exists():
                context_args["storage_state"] = str(storage)
                logger.info("Using Playwright storage: %s", storage)
            ctx = browser.new_context(**context_args)
            page_obj = ctx.new_page()
            logger.info("Navigating to %s", url)
            page_obj.goto(url, timeout=60000)
            page_obj.wait_for_load_state("networkidle", timeout=30000)
            page_obj.screenshot(path=str(screenshot_path), full_page=True)
            logger.info("Saved screenshot: %s", screenshot_path)
            ctx.close()
            browser.close()