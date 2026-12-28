
import uuid
from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import select

from marketpulse.application.use_cases.generate_forecast import (
    GenerateForecastUseCase,
)
from marketpulse.infrastructure.database.models.listing import Listing
from marketpulse.infrastructure.database.session import SessionLocal


REFERENCE_DATE = date.today()

def test_generate_forecast() -> None:
    with SessionLocal() as session:
        listing = session.scalars(
            select(Listing).limit(1)
        ).first()

        if listing is None:
            raise RuntimeError(
                "No listing found. Create test data first."
            )

        use_case = GenerateForecastUseCase()

        forecast = use_case.execute(
            session=session,
            listing_id=listing.id,
            horizon_days=30,
            reference_date=REFERENCE_DATE,
        )

        print("Forecast successfully generated!")
        print(f"Forecast ID: {forecast.id}")
        print(f"Listing ID: {forecast.listing_id}")
        print(f"Predicted units: {forecast.predicted_units}")
        print(f"Model: {forecast.model_name}")

        saved_forecast = session.get(
            type(forecast),
            forecast.id,
        )

        assert saved_forecast is not None
        assert saved_forecast.predicted_units >= Decimal("0")
        assert saved_forecast.horizon_days == 30

        print("Forecast integration test passed!")


if __name__ == "__main__":
    test_generate_forecast()

