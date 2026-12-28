from datetime import datetime, timezone
from decimal import Decimal
from types import SimpleNamespace
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from marketpulse.main import app
from marketpulse.presentation.api.dependencies import get_db
from marketpulse.presentation.api.routers import (
    replenishments as replenishments_module,
)


@pytest.fixture
def replenishment_records():
    recommended = SimpleNamespace(
        id=uuid4(),
        forecast_id=uuid4(),
        inventory_id=uuid4(),
        forecasted_demand=Decimal("120.000"),
        available_quantity=40,
        minimum_stock=30,
        recommended_quantity=110,
        status="recommended",
        created_at=datetime(2026, 12, 26, tzinfo=timezone.utc),
    )

    pending = SimpleNamespace(
        id=uuid4(),
        forecast_id=uuid4(),
        inventory_id=uuid4(),
        forecasted_demand=Decimal("50.000"),
        available_quantity=20,
        minimum_stock=30,
        recommended_quantity=60,
        status="pending",
        created_at=datetime(2026, 12, 25, tzinfo=timezone.utc),
    )

    return [recommended, pending]


@pytest.fixture
def client(monkeypatch, replenishment_records):
    class FakeReplenishmentRepository:

        def __init__(self, session):
            self.records = replenishment_records

        def list_all(self, status=None):
            if status is None:
                return self.records

            return [
                item
                for item in self.records
                if item.status == status
            ]

        def get_by_id(self, replenishment_id):
            return next(
                (
                    item
                    for item in self.records
                    if item.id == replenishment_id
                ),
                None,
            )

    monkeypatch.setattr(
        replenishments_module,
        "SQLAlchemyReplenishmentRepository",
        FakeReplenishmentRepository,
    )

    app.dependency_overrides[get_db] = lambda: object()

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


def test_list_replenishments_returns_200(client):
    response = client.get("/replenishments")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_filter_replenishments_by_status(client):
    response = client.get(
        "/replenishments",
        params={"status": "recommended"},
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["status"] == "recommended"
    assert data[0]["recommended_quantity"] == 110


def test_get_replenishment_by_id(
    client,
    replenishment_records,
):
    replenishment_id = replenishment_records[0].id

    response = client.get(
        f"/replenishments/{replenishment_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == str(replenishment_id)


def test_get_nonexistent_replenishment_returns_404(client):
    response = client.get(
        f"/replenishments/{uuid4()}"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Replenishment not found."


def test_invalid_status_returns_422(client):
    response = client.get(
        "/replenishments",
        params={"status": "invalid_status"},
    )

    assert response.status_code == 422


def test_invalid_uuid_returns_422(client):
    response = client.get(
        "/replenishments/not-a-valid-uuid"
    )

    assert response.status_code == 422