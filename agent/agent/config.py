from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional, Union, List


@dataclass
class AgentConfig:
    target: str
    pages: list[str]
    mode: str
    target_base_url: str
    openai_api_key: Optional[str]
    openai_model: str


def load_config(
    target: Optional[str] = None,
    pages: Optional[Union[str, List[str]]] = None,
    mode: Optional[str] = None,
) -> AgentConfig:
    target_final = target or os.getenv("AGENT_TARGET", "asana")

    pages_raw: Union[str, List[str]] = pages if pages is not None else os.getenv("AGENT_PAGES", "home,projects,tasks")
    if isinstance(pages_raw, list):
        page_list = [p.strip() for p in pages_raw if isinstance(p, str) and p.strip()]
    else:
        page_list = [p.strip() for p in str(pages_raw).split(",") if p.strip()]

    mode_raw = mode or os.getenv("AGENT_MODE", "both")
    mode_final = mode_raw if mode_raw in ("frontend", "backend", "both") else "both"

    target_base_url = os.getenv("TARGET_BASE_URL", "https://app.asana.com/")
    openai_api_key = os.getenv("OPENAI_API_KEY") or None
    openai_model = os.getenv("OPENAI_MODEL", "gpt-4")

    return AgentConfig(
        target=target_final,
        pages=page_list,
        mode=mode_final,
        target_base_url=target_base_url,
        openai_api_key=openai_api_key,
        openai_model=openai_model,
    )