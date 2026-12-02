import pytest
from fastapi.testclient import TestClient

from src.main import VERSION, create_app


@pytest.fixture
def client():
    with TestClient(create_app()) as session:
        yield session


def test_health_and_version(client, monkeypatch):
    monkeypatch.setenv("APP_ENV", "staging")
    assert client.get("/health").json() == {"status": "ok", "environment": "staging"}
    assert client.get("/").json()["version"] == VERSION


def test_task_lifecycle(client):
    created = client.post("/todos", json={"title": "Сдать лабораторную"})
    assert created.status_code == 201
    task = created.json()
    url = f"/todos/{task['id']}"
    assert client.get("/todos").json() == [task]
    assert client.get(url).json() == task
    assert client.patch(url, json={"done": True}).json()["done"] is True
    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404


def test_invalid_title(client):
    assert client.post("/todos", json={"title": ""}).status_code == 422


def test_filter_by_category(client):
    client.post("/todos", json={"title": "Лабораторная", "category": "study"})
    client.post("/todos", json={"title": "Покупки", "category": "home"})
    response = client.get("/todos", params={"category": "study"})
    assert response.status_code == 200
    assert [task["title"] for task in response.json()] == ["Лабораторная"]
    assert client.get("/todos?category=missing").json() == []
