import uuid
from abc import ABC, abstractmethod

from marketpulse.infrastructure.database.models.replenishment import (
    Replenishment,
)

class ReplenishmentRepository(ABC):
    """Contract for replenishment data access."""

    @abstractmethod
    def get_by_id(
        self,
        replenishment_id: uuid.UUID,
    ) -> Replenishment | None:
        """Retrieve a replenishment recommendation by ID."""
        raise NotImplementedError

    @abstractmethod
    def list_all(
        self,
        status: str | None = None,
        sku: str | None = None,
        marketplace_code: str | None = None,
        location_code: str | None = None,
        horizon_days: int | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> list[Replenishment]:
        """List replenishments using optional filters."""
        raise NotImplementedError

    @abstractmethod
    def count_all(
        self,
        status: str | None = None,
        sku: str | None = None,
        marketplace_code: str | None = None,
        location_code: str | None = None,
        horizon_days: int | None = None,
    ) -> int:
        """Count all replenishments matching the supplied filters."""
        raise NotImplementedError