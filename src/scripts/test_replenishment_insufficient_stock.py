
from datetime import date
from decimal import Decimal

from sqlalchemy import select

from marketpulse.application.use_cases.generate_forecast import (
    GenerateForecastUseCase,
)
from marketpulse.application.use_cases.generate_replenishment import (
    GenerateReplenishmentUseCase,
)
from marketpulse.infrastructure.database.models.inventory import Inventory
from marketpulse.infrastructure.database.models.listing import Listing
from marketpulse.infrastructure.database.models.replenishment import (
    Replenishment,
)
from marketpulse.infrastructure.database.session import SessionLocal


def test_replenishment_with_insufficient_stock() -> None:
    with SessionLocal() as session:
        listing = session.scalars(
            select(Listing).where(
                Listing.external_id == "DEMO-LISTING-001"
            )
        ).first()

        if listing is None:
            raise RuntimeError("Demo listing not found.")

        inventory = session.scalars(
            select(Inventory).where(
                Inventory.product_id == listing.product_id,
                Inventory.location_code == "DEMO_WAREHOUSE",
            )
        ).first()

        if inventory is None:
            raise RuntimeError("Demo inventory not found.")

        # Simulate insufficient stock
        inventory.quantity_on_hand = 50
        inventory.quantity_reserved = 10
        inventory.minimum_stock = 30

        session.commit()

        # Generate a fresh forecast
        forecast = GenerateForecastUseCase().execute(
            session=session,
            listing_id=listing.id,
            horizon_days=30,
            reference_date=date.today(),
        )

        # Generate replenishment
        replenishment = GenerateReplenishmentUseCase().execute(
            session=session,
            forecast_id=forecast.id,
            inventory_id=inventory.id,
        )

        expected_quantity = max(
            0,
            int(
                (
                    forecast.predicted_units
                    + Decimal(inventory.minimum_stock)
                    - Decimal(inventory.available_quantity)
                ).to_integral_value(rounding="ROUND_CEILING")
            ),
        )

        assert replenishment.recommended_quantity == expected_quantity
        assert replenishment.recommended_quantity > 0
        assert replenishment.status == "recommended"

        saved = session.scalars(
            select(Replenishment).where(
                Replenishment.forecast_id == forecast.id,
                Replenishment.inventory_id == inventory.id,
            )
        ).one_or_none()

        assert saved is not None
        assert saved.recommended_quantity > 0

        print("Insufficient stock test passed!")
        print(f"Forecasted demand: {forecast.predicted_units}")
        print(f"Available stock: {inventory.available_quantity}")
        print(f"Minimum stock: {inventory.minimum_stock}")
        print(f"Recommended replenishment: {saved.recommended_quantity}")
        print(f"Status: {saved.status}")


if __name__ == "__main__":
    test_replenishment_with_insufficient_stock()