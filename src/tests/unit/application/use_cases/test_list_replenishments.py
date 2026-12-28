from unittest.mock import create_autospec
from uuid import uuid4

import pytest

from marketpulse.application.use_cases.list_replenishments import (
    ListReplenishmentsUseCase,
)
from marketpulse.domain.interfaces.replenishment_repository import (
    ReplenishmentRepository,
)

@pytest.fixture
def repository():
    return create_autospec(
        ReplenishmentRepository,
        instance=True,
    )


@pytest.fixture
def use_case(repository):
    return ListReplenishmentsUseCase(repository)


def test_list_all_replenishments(use_case, repository):
    replenishments = [object(), object()]
    repository.list_all.return_value = replenishments

    result = use_case.execute()

    assert result == replenishments
    repository.list_all.assert_called_once_with(
        status=None,
        sku=None,
        marketplace_code=None,
        location_code=None,
        horizon_days=None,
    )


def test_list_replenishments_by_status(use_case, repository):
    replenishments = [object()]
    repository.list_all.return_value = replenishments

    result = use_case.execute(status="recommended")

    assert result == replenishments
    repository.list_all.assert_called_once_with(
        status="recommended",
        sku=None,
        marketplace_code=None,
        location_code=None,
        horizon_days=None,
    )


def test_filter_by_sku(use_case, repository):
    use_case.execute(sku="MP-DEMO-001")

    repository.list_all.assert_called_once_with(
        status=None,
        sku="MP-DEMO-001",
        marketplace_code=None,
        location_code=None,
        horizon_days=None,
    )


def test_filter_by_marketplace(use_case, repository):
    use_case.execute(marketplace_code="AMAZON")

    repository.list_all.assert_called_once_with(
        status=None,
        sku=None,
        marketplace_code="AMAZON",
        location_code=None,
        horizon_days=None,
    )


def test_filter_by_location(use_case, repository):
    use_case.execute(location_code="DEMO_WAREHOUSE")

    repository.list_all.assert_called_once_with(
        status=None,
        sku=None,
        marketplace_code=None,
        location_code="DEMO_WAREHOUSE",
        horizon_days=None,
    )


@pytest.mark.parametrize("horizon", [30, 60])
def test_filter_by_horizon(use_case, repository, horizon):
    use_case.execute(horizon_days=horizon)

    repository.list_all.assert_called_once_with(
        status=None,
        sku=None,
        marketplace_code=None,
        location_code=None,
        horizon_days=horizon,
    )


def test_combined_filters(use_case, repository):
    use_case.execute(
        status="recommended",
        sku="MP-DEMO-001",
        marketplace_code="AMAZON",
        location_code="DEMO_WAREHOUSE",
        horizon_days=30,
    )

    repository.list_all.assert_called_once_with(
        status="recommended",
        sku="MP-DEMO-001",
        marketplace_code="AMAZON",
        location_code="DEMO_WAREHOUSE",
        horizon_days=30,
    )


def test_get_replenishment_by_id(use_case, repository):
    replenishment_id = uuid4()
    replenishment = object()
    repository.get_by_id.return_value = replenishment

    result = use_case.execute(
        replenishment_id=replenishment_id
    )

    assert result is replenishment
    repository.get_by_id.assert_called_once_with(
        replenishment_id
    )


def test_invalid_status_raises_value_error(use_case, repository):
    with pytest.raises(ValueError, match="Invalid replenishment status"):
        use_case.execute(status="invalid_status")

    repository.list_all.assert_not_called()
    repository.get_by_id.assert_not_called()


def test_invalid_horizon_raises_value_error(use_case, repository):
    with pytest.raises(ValueError, match="Invalid forecast horizon"):
        use_case.execute(horizon_days=90)

    repository.list_all.assert_not_called()
    repository.get_by_id.assert_not_called()


def test_get_nonexistent_replenishment(use_case, repository):
    replenishment_id = uuid4()
    repository.get_by_id.return_value = None

    result = use_case.execute(
        replenishment_id=replenishment_id
    )

    assert result is None