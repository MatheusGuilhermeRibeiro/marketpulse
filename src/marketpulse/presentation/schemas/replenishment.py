from datetime import date, datetime
from decimal import Decimal
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


ReplenishmentStatus = Literal[
    "pending",
    "recommended",
    "no_replenishment",
]


class ProductSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    sku: str
    name: str
    brand: str | None
    category: str | None


class MarketplaceSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    code: str


class ListingSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    external_id: str
    title: str
    price: Decimal
    currency: str
    status: str
    marketplace: MarketplaceSummary


class InventorySummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    location_code: str
    quantity_on_hand: int
    quantity_reserved: int
    available_quantity: int
    minimum_stock: int
    product: ProductSummary


class ForecastSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    horizon_days: int
    target_start_date: date
    target_end_date: date
    predicted_units: Decimal
    lower_bound: Decimal | None
    upper_bound: Decimal | None
    model_name: str
    model_version: str | None
    listing: ListingSummary


class ReplenishmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    forecast_id: UUID
    inventory_id: UUID

    forecasted_demand: Decimal
    available_quantity: int
    minimum_stock: int
    recommended_quantity: int

    status: ReplenishmentStatus
    created_at: datetime

    inventory: InventorySummary
    forecast: ForecastSummary


class ReplenishmentListResponse(BaseModel):
    total: int = Field(ge=0)
    limit: int = Field(ge=1, le=100)
    offset: int = Field(ge=0)
    items: list[ReplenishmentResponse]