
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


REFERENCE_DATE = date.today()


def test_generate_replenishment_integration() -> None:
    with SessionLocal() as session:
        listing = session.scalars(
            select(Listing).where(
                Listing.external_id == "DEMO-LISTING-001"
            )
        ).first()

        if listing is None:
            raise RuntimeError(
                "Demo listing not found. Run seed_demo_data.py first."
            )

        inventory = session.scalars(
            select(Inventory).where(
                Inventory.product_id == listing.product_id,
                Inventory.location_code == "DEMO_WAREHOUSE",
            )
        ).first()

        if inventory is None:
            raise RuntimeError(
                "Demo inventory not found. Run seed_demo_data.py first."
            )

        # 1. Generate forecast
        forecast_use_case = GenerateForecastUseCase()

        forecast = forecast_use_case.execute(
            session=session,
            listing_id=listing.id,
            horizon_days=30,
            reference_date=REFERENCE_DATE,
        )

        # 2. Generate replenishment
        replenishment_use_case = GenerateReplenishmentUseCase()

        replenishment = replenishment_use_case.execute(
            session=session,
            forecast_id=forecast.id,
            inventory_id=inventory.id,
        )

        print("Replenishment successfully generated!")
        print(f"Forecast ID: {forecast.id}")
        print(f"Inventory ID: {inventory.id}")
        print(f"Forecasted demand: {replenishment.forecasted_demand}")
        print(f"Available quantity: {replenishment.available_quantity}")
        print(f"Minimum stock: {replenishment.minimum_stock}")
        print(
            f"Recommended quantity: "
            f"{replenishment.recommended_quantity}"
        )
        print(f"Status: {replenishment.status}")

        # 3. Validate persistence
        saved_replenishment = session.scalars(
            select(Replenishment).where(
                Replenishment.forecast_id == forecast.id,
                Replenishment.inventory_id == inventory.id,
            )
        ).one_or_none()

        assert saved_replenishment is not None
        assert saved_replenishment.id == replenishment.id
        assert saved_replenishment.recommended_quantity >= 0
        assert saved_replenishment.forecasted_demand == forecast.predicted_units

        # 4. Validate idempotency
        repeated_replenishment = replenishment_use_case.execute(
            session=session,
            forecast_id=forecast.id,
            inventory_id=inventory.id,
        )

        assert repeated_replenishment.id == replenishment.id

        total_records = session.scalars(
            select(Replenishment).where(
                Replenishment.forecast_id == forecast.id,
                Replenishment.inventory_id == inventory.id,
            )
        ).all()

        assert len(total_records) == 1

        print("Persistence: success")
        print("Idempotency: success")
        print("Replenishment integration test passed!")


if __name__ == "__main__":
    test_generate_replenishment_integration()