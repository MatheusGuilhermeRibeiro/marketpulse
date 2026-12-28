
import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from marketpulse.infrastructure.database.base import Base


class Forecast(Base):
    __tablename__ = "forecasts"

    __table_args__ = (
        CheckConstraint(
            "horizon_days > 0",
            name="ck_forecasts_horizon_positive",
        ),
        CheckConstraint(
            "predicted_units >= 0",
            name="ck_forecasts_predicted_units_non_negative",
        ),
        CheckConstraint(
            "lower_bound IS NULL OR lower_bound >= 0",
            name="ck_forecasts_lower_bound_non_negative",
        ),
        CheckConstraint(
            "upper_bound IS NULL OR upper_bound >= 0",
            name="ck_forecasts_upper_bound_non_negative",
        ),
        CheckConstraint(
            "lower_bound IS NULL OR lower_bound <= predicted_units",
            name="ck_forecasts_lower_bound_valid",
        ),
        CheckConstraint(
            "upper_bound IS NULL OR upper_bound >= predicted_units",
            name="ck_forecasts_upper_bound_valid",
        ),
        CheckConstraint(
            "target_end_date >= target_start_date",
            name="ck_forecasts_target_period_valid",
        ),
        Index(
            "ix_forecasts_listing_generated_at",
            "listing_id",
            "generated_at",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    listing_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("listings.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    horizon_days: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    target_start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    target_end_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    predicted_units: Mapped[Decimal] = mapped_column(
        Numeric(12, 3),
        nullable=False,
    )

    lower_bound: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 3),
        nullable=True,
    )

    upper_bound: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 3),
        nullable=True,
    )

    model_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    model_version: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    generated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    listing: Mapped["Listing"] = relationship(
        back_populates="forecasts",
    )
