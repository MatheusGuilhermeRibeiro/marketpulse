
import uuid
from decimal import Decimal
from unittest.mock import MagicMock

import pytest

from marketpulse.application.use_cases.generate_replenishment import (
    GenerateReplenishmentUseCase,
)
from marketpulse.infrastructure.database.models.forecast import Forecast
from marketpulse.infrastructure.database.models.inventory import Inventory
from marketpulse.infrastructure.database.models.replenishment import (
    Replenishment,
)


def create_use_case():
    service = MagicMock()
    use_case = GenerateReplenishmentUseCase(
        replenishment_service=service
    )
    return use_case, service


def test_generate_replenishment_persists_result():
    use_case, service = create_use_case()
    session = MagicMock()

    forecast_id = uuid.uuid4()
    inventory_id = uuid.uuid4()

    forecast = MagicMock(spec=Forecast)
    inventory = MagicMock(spec=Inventory)
    replenishment = MagicMock(spec=Replenishment)

    session.get.side_effect = [forecast, inventory]
    session.scalars.return_value.one_or_none.return_value = None
    service.calculate_replenishment.return_value = replenishment

    result = use_case.execute(
        session=session,
        forecast_id=forecast_id,
        inventory_id=inventory_id,
    )

    assert result is replenishment
    service.calculate_replenishment.assert_called_once_with(
        forecast=forecast,
        inventory=inventory,
    )
    session.add.assert_called_once_with(replenishment)
    session.commit.assert_called_once()
    session.refresh.assert_called_once_with(replenishment)


def test_generate_replenishment_returns_existing_record():
    use_case, service = create_use_case()
    session = MagicMock()

    forecast_id = uuid.uuid4()
    inventory_id = uuid.uuid4()

    forecast = MagicMock(spec=Forecast)
    inventory = MagicMock(spec=Inventory)
    existing = MagicMock(spec=Replenishment)

    session.get.side_effect = [forecast, inventory]
    session.scalars.return_value.one_or_none.return_value = existing

    result = use_case.execute(
        session=session,
        forecast_id=forecast_id,
        inventory_id=inventory_id,
    )

    assert result is existing
    service.calculate_replenishment.assert_not_called()
    session.add.assert_not_called()
    session.commit.assert_not_called()


def test_generate_replenishment_raises_when_forecast_not_found():
    use_case, service = create_use_case()
    session = MagicMock()

    session.get.return_value = None

    with pytest.raises(ValueError, match="Forecast not found"):
        use_case.execute(
            session=session,
            forecast_id=uuid.uuid4(),
            inventory_id=uuid.uuid4(),
        )

    service.calculate_replenishment.assert_not_called()
    session.commit.assert_not_called()


def test_generate_replenishment_raises_when_inventory_not_found():
    use_case, service = create_use_case()
    session = MagicMock()

    forecast = MagicMock(spec=Forecast)
    session.get.side_effect = [forecast, None]

    with pytest.raises(ValueError, match="Inventory record not found"):
        use_case.execute(
            session=session,
            forecast_id=uuid.uuid4(),
            inventory_id=uuid.uuid4(),
        )

    service.calculate_replenishment.assert_not_called()
    session.commit.assert_not_called()