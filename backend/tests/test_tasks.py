from __future__ import annotations

from typing import Any

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def _request(params: dict[str, Any]) -> tuple[int, dict]:
    response = client.get("/tasks/", params=params)
    return response.status_code, response.json()


def test_tasks_label_edge_cases() -> None:
    cases = [
        {"label": ""},
        {"label": None},
        {"label": "x" * 256},
        {"label": "special-!@#$%^&*()"},
    ]

    for params in cases:
        code, body = _request({k: v for k, v in params.items() if v is not None})
        assert code == 200
        assert isinstance(body, list)


def test_tasks_parameter_combinations() -> None:
    combinations = [
        {"project_id": 1, "assignee_id": None, "label": "bug"},
        {"project_id": None, "assignee_id": 2, "label": ""},
        {"project_id": 999999, "assignee_id": 3, "label": "special-!@"},
    ]

    for combo in combinations:
        params = {k: v for k, v in combo.items() if v is not None}
        code, body = _request(params)
        assert code == 200
        assert isinstance(body, list)
        if body:
            first = body[0]
            assert "id" in first
            assert "name" in first


