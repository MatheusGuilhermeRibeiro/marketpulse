import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from marketpulse.domain.interfaces.replenishment_repository import (
    ReplenishmentRepository,
)
from marketpulse.infrastructure.database.models.forecast import Forecast
from marketpulse.infrastructure.database.models.inventory import Inventory
from marketpulse.infrastructure.database.models.listing import Listing
from marketpulse.infrastructure.database.models.replenishment import Replenishment
from marketpulse.infrastructure.database.models.marketplace import Marketplace
from marketpulse.infrastructure.database.models.product import Product
from sqlalchemy import func, select

class SQLAlchemyReplenishmentRepository(ReplenishmentRepository):
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_id(
        self,
        replenishment_id: uuid.UUID,
    ) -> Replenishment | None:
        statement = (
            select(Replenishment)
            .options(
                joinedload(Replenishment.inventory).joinedload(
                    Inventory.product
                ),
                joinedload(Replenishment.forecast)
                .joinedload(Forecast.listing)
                .joinedload(Listing.marketplace),
            )
            .where(Replenishment.id == replenishment_id)
        )

        return self.session.scalars(statement).unique().one_or_none()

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

        statement = (
            select(Replenishment)
            .options(
                joinedload(Replenishment.inventory).joinedload(
                    Inventory.product
                ),
                joinedload(Replenishment.forecast)
                .joinedload(Forecast.listing)
                .joinedload(Listing.marketplace),
            )
            .order_by(
                Replenishment.created_at.desc(),
                Replenishment.id.desc(),
            )
        )

        if status is not None:
            statement = statement.where(
                Replenishment.status == status
            )

        if sku is not None:
            statement = statement.where(
                Replenishment.inventory.has(
                    Inventory.product.has(Product.sku == sku)
                )
            )

        if marketplace_code is not None:
            statement = statement.where(
                Replenishment.forecast.has(
                    Forecast.listing.has(
                        Listing.marketplace.has(
                            Marketplace.code == marketplace_code
                        )
                    )
                )
            )

        if location_code is not None:
            statement = statement.where(
                Replenishment.inventory.has(
                    Inventory.location_code == location_code
                )
            )

        if horizon_days is not None:
            statement = statement.where(
                Replenishment.forecast.has(
                    Forecast.horizon_days == horizon_days
                )
            )

        statement = statement.limit(limit).offset(offset)

        return list(
            self.session.scalars(statement).unique().all()
        )

    def count_all(
            self,
            status: str | None = None,
            sku: str | None = None,
            marketplace_code: str | None = None,
            location_code: str | None = None,
            horizon_days: int | None = None,
    ) -> int:

        statement = select(func.count()).select_from(Replenishment)

        if status is not None:
            statement = statement.where(
                Replenishment.status == status
            )

        if sku is not None:
            statement = statement.where(
                Replenishment.inventory.has(
                    Inventory.product.has(Product.sku == sku)
                )
            )

        if marketplace_code is not None:
            statement = statement.where(
                Replenishment.forecast.has(
                    Forecast.listing.has(
                        Listing.marketplace.has(
                            Marketplace.code == marketplace_code
                        )
                    )
                )
            )

        if location_code is not None:
            statement = statement.where(
                Replenishment.inventory.has(
                    Inventory.location_code == location_code
                )
            )

        if horizon_days is not None:
            statement = statement.where(
                Replenishment.forecast.has(
                    Forecast.horizon_days == horizon_days
                )
            )

        return self.session.scalar(statement) or 0