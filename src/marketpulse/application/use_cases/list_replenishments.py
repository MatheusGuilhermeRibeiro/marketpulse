from uuid import UUID

from marketpulse.domain.interfaces.replenishment_repository import (
    ReplenishmentRepository,
)
from marketpulse.infrastructure.database.models.replenishment import (
    Replenishment,
)


class ListReplenishmentsUseCase:
    """Retrieves replenishment recommendations using optional filters."""

    VALID_STATUSES = {
        "pending",
        "recommended",
        "no_replenishment",
    }

    VALID_HORIZONS = {30, 60}

    def __init__(
        self,
        repository: ReplenishmentRepository,
    ) -> None:
        self.repository = repository

    def _validate_filters(
        self,
        status: str | None,
        horizon_days: int | None,
    ) -> None:
        if status is not None and status not in self.VALID_STATUSES:
            raise ValueError(
                f"Invalid replenishment status: {status}"
            )

        if (
            horizon_days is not None
            and horizon_days not in self.VALID_HORIZONS
        ):
            raise ValueError(
                f"Invalid forecast horizon: {horizon_days}"
            )

    def execute(
        self,
        replenishment_id: UUID | None = None,
        status: str | None = None,
        sku: str | None = None,
        marketplace_code: str | None = None,
        location_code: str | None = None,
        horizon_days: int | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> list[Replenishment] | Replenishment | None:

        self._validate_filters(status, horizon_days)

        if not 1 <= limit <= 100:
            raise ValueError("Limit must be between 1 and 100.")

        if offset < 0:
            raise ValueError("Offset cannot be negative.")

        if replenishment_id is not None:
            return self.repository.get_by_id(replenishment_id)

        return self.repository.list_all(
            status=status,
            sku=sku,
            marketplace_code=marketplace_code,
            location_code=location_code,
            horizon_days=horizon_days,
            limit=limit,
            offset=offset,
        )

    def count(
        self,
        status: str | None = None,
        sku: str | None = None,
        marketplace_code: str | None = None,
        location_code: str | None = None,
        horizon_days: int | None = None,
    ) -> int:

        self._validate_filters(status, horizon_days)

        return self.repository.count_all(
            status=status,
            sku=sku,
            marketplace_code=marketplace_code,
            location_code=location_code,
            horizon_days=horizon_days,
        )