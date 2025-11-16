from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_home_summary_shape() -> None:
  response = client.get("/home/summary")
  assert response.status_code == 200
  body = response.json()
  assert "recent_projects" in body
  assert "my_tasks_overview" in body

