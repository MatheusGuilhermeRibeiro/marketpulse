
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from marketpulse.infrastructure.database.base import Base


class Replenishment(Base):
    __tablename__ = "replenishments"

    __table_args__ = (
        UniqueConstraint(
            "forecast_id",
            "inventory_id",
            name="uq_replenishments_forecast_inventory",
        ),
        CheckConstraint(
            "forecasted_demand >= 0",
            name="ck_replenishments_demand_non_negative",
        ),
        CheckConstraint(
            "available_quantity >= 0",
            name="ck_replenishments_available_non_negative",
        ),
        CheckConstraint(
            "minimum_stock >= 0",
            name="ck_replenishments_minimum_stock_non_negative",
        ),
        CheckConstraint(
            "recommended_quantity >= 0",
            name="ck_replenishments_recommended_non_negative",
        ),
        CheckConstraint(
            "status IN ('pending', 'recommended', 'no_replenishment')",
            name="ck_replenishments_status_valid",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    forecast_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("forecasts.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    inventory_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("inventory.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    forecasted_demand: Mapped[Decimal] = mapped_column(
        Numeric(12, 3),
        nullable=False,
    )

    available_quantity: Mapped[int] = mapped_column(
        nullable=False,
    )

    minimum_stock: Mapped[int] = mapped_column(
        nullable=False,
    )

    recommended_quantity: Mapped[int] = mapped_column(
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="pending",
        server_default="pending",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    forecast: Mapped["Forecast"] = relationship()

    inventory: Mapped["Inventory"] = relationship()