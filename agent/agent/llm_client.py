from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class LLMConfig:
    api_key: Optional[str]
    model: str = "gpt-4"


class LLMClient:
    """Thin abstraction over an LLM provider. Minimal placeholder implementation."""

    def __init__(self, config: LLMConfig) -> None:
        self.config = config
        if config.api_key:
            os.environ["OPENAI_API_KEY"] = config.api_key

    def generate_frontend_code(self, context: dict[str, Any]) -> str:
        page = context.get("page", "page")
        return f"// Generated placeholder for {page}\nexport default function {page.capitalize()}() {{ return <div>Placeholder for {page}</div>; }}"

    def infer_backend_schema(self, samples: list[dict[str, Any]]) -> dict[str, Any]:
        schema: dict[str, Any] = {}
        for s in samples:
            for k, v in s.items():
                schema.setdefault(k, {"types": set()})["types"].add(type(v).__name__)
        return {k: {"types": list(v["types"])} for k, v in schema.items()}