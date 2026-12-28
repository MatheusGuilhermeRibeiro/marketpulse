
import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from marketpulse.infrastructure.database.base import Base


class ProductMetric(Base):
    __tablename__ = "product_metrics"

    __table_args__ = (
        UniqueConstraint(
            "listing_id",
            "metric_date",
            name="uq_product_metrics_listing_date",
        ),
        CheckConstraint(
            "visits >= 0",
            name="ck_product_metrics_visits_non_negative",
        ),
        CheckConstraint(
            "units_sold >= 0",
            name="ck_product_metrics_units_sold_non_negative",
        ),
        CheckConstraint(
            "revenue >= 0",
            name="ck_product_metrics_revenue_non_negative",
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

    metric_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
        index=True,
    )

    visits: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    units_sold: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    revenue: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
        nullable=False,
        default=Decimal("0.00"),
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    listing: Mapped["Listing"] = relationship(
        back_populates="metrics",
    )

    @property
    def conversion_rate(self) -> Decimal | None:
        if self.visits == 0:
            return None

        return (
            Decimal(self.units_sold)
            / Decimal(self.visits)
            * Decimal("100")
        )
