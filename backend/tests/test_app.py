"""Tests for the FastAPI application."""

import pytest
from fastapi.testclient import TestClient

from backend.app import app


@pytest.fixture
def client():
    return TestClient(app)


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


def test_task_endpoint_no_task(client):
    response = client.post("/task", json={})
    assert response.status_code == 400


def test_websocket_endpoint(client):
    with client.websocket_connect("/ws") as websocket:
        data = websocket.receive_json()
        assert data["type"] == "connected"

