
import uuid
from decimal import Decimal

from marketpulse.application.services.replenishment_service import (
    ReplenishmentService,
)
from marketpulse.infrastructure.database.models.forecast import Forecast
from marketpulse.infrastructure.database.models.inventory import Inventory


def test_calculate_replenishment_when_stock_is_insufficient():
    service = ReplenishmentService()

    forecast = Forecast(
        id=uuid.uuid4(),
        predicted_units=Decimal("138.000"),
    )

    inventory = Inventory(
        id=uuid.uuid4(),
        quantity_on_hand=100,
        quantity_reserved=15,
        minimum_stock=30,
    )

    result = service.calculate_replenishment(
        forecast=forecast,
        inventory=inventory,
    )

    assert result.forecasted_demand == Decimal("138.000")
    assert result.available_quantity == 85
    assert result.minimum_stock == 30
    assert result.recommended_quantity == 83
    assert result.status == "recommended"


def test_calculate_replenishment_when_stock_is_sufficient():
    service = ReplenishmentService()

    forecast = Forecast(
        id=uuid.uuid4(),
        predicted_units=Decimal("138.000"),
    )

    inventory = Inventory(
        id=uuid.uuid4(),
        quantity_on_hand=200,
        quantity_reserved=15,
        minimum_stock=30,
    )

    result = service.calculate_replenishment(
        forecast=forecast,
        inventory=inventory,
    )

    assert result.available_quantity == 185
    assert result.recommended_quantity == 0
    assert result.status == "no_replenishment"


def test_calculate_replenishment_rounds_decimal_demand_up():
    service = ReplenishmentService()

    forecast = Forecast(
        id=uuid.uuid4(),
        predicted_units=Decimal("100.250"),
    )

    inventory = Inventory(
        id=uuid.uuid4(),
        quantity_on_hand=100,
        quantity_reserved=0,
        minimum_stock=0,
    )

    result = service.calculate_replenishment(
        forecast=forecast,
        inventory=inventory,
    )

    assert result.recommended_quantity == 1
    assert result.status == "recommended"
