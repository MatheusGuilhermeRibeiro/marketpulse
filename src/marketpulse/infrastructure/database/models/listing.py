
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Numeric,
    String,
    Uuid,
    func,
    UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from marketpulse.infrastructure.database.base import Base


class Listing(Base):
    __tablename__ = "listings"

    __table_args__ = (
        CheckConstraint(
            "price >= 0",
            name="ck_listings_price_non_negative",
        ),
        Index(
            "ix_listings_product_marketplace",
            "product_id",
            "marketplace_id",
        ),
        UniqueConstraint(
            "marketplace_id",
            "external_id",
            name="uq_listing_marketplace_external_id",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("products.id", ondelete="RESTRICT"),
        nullable=False,
    )

    marketplace_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("marketplaces.id", ondelete="RESTRICT"),
        nullable=False,
    )

    external_id: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )

    currency: Mapped[str] = mapped_column(
        String(3),
        default="BRL",
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="active",
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    product: Mapped["Product"] = relationship(
        back_populates="listings",
    )

    marketplace: Mapped["Marketplace"] = relationship(
        back_populates="listings",
    )

    metrics: Mapped[list["ProductMetric"]] = relationship(
        back_populates="listing",
    )

    forecasts: Mapped[list["Forecast"]] = relationship(
        back_populates="listing",
    )
