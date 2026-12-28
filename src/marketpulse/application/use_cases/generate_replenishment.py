
import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from marketpulse.application.services.replenishment_service import (
    ReplenishmentService,
)
from marketpulse.infrastructure.database.models.forecast import Forecast
from marketpulse.infrastructure.database.models.inventory import Inventory
from marketpulse.infrastructure.database.models.replenishment import (
    Replenishment,
)


class GenerateReplenishmentUseCase:
    """
    Retrieves forecast and inventory data, calculates
    replenishment recommendations and persists the result.
    """

    def __init__(
        self,
        replenishment_service: ReplenishmentService | None = None,
    ) -> None:
        self.replenishment_service = (
            replenishment_service or ReplenishmentService()
        )

    def execute(
        self,
        session: Session,
        forecast_id: uuid.UUID,
        inventory_id: uuid.UUID,
    ) -> Replenishment:

        forecast = session.get(Forecast, forecast_id)

        if forecast is None:
            raise ValueError(
                "Forecast not found."
            )

        inventory = session.get(Inventory, inventory_id)

        if inventory is None:
            raise ValueError(
                "Inventory record not found."
            )

        existing_statement = select(Replenishment).where(
            Replenishment.forecast_id == forecast_id,
            Replenishment.inventory_id == inventory_id,
        )

        existing_replenishment = session.scalars(
            existing_statement
        ).one_or_none()

        if existing_replenishment is not None:
            return existing_replenishment

        replenishment = (
            self.replenishment_service.calculate_replenishment(
                forecast=forecast,
                inventory=inventory,
            )
        )

        try:
            session.add(replenishment)
            session.commit()
            session.refresh(replenishment)

        except Exception:
            session.rollback()
            raise

        return replenishment