from __future__ import annotations

from typing import Any

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def _request(params: dict[str, Any]) -> tuple[int, list[dict[str, Any]]]:
  response = client.get("/projects/", params=params)
  return response.status_code, response.json()


def test_projects_search_edge_cases() -> None:
  cases = [
      {"q": ""},
      {"q": None},
      {"q": "x" * 256},
      {"q": "special-!@#$%^&*()"},
  ]

  for params in cases:
      code, body = _request({k: v for k, v in params.items() if v is not None})
      assert code == 200
      assert isinstance(body, list)
      if body:
          assert "name" in body[0]


