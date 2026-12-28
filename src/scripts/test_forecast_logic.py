
import uuid
from datetime import date
from decimal import Decimal

from marketpulse.infrastructure.database.models.forecast import Forecast


forecast = Forecast(
    listing_id=uuid.uuid4(),
    horizon_days=30,
    target_start_date=date(2026, 12, 25),
    target_end_date=date(2027, 1, 23),
    predicted_units=Decimal("100.000"),
    lower_bound=Decimal("85.000"),
    upper_bound=Decimal("115.000"),
    model_name="moving_average",
    model_version="1.0",
)

assert forecast.horizon_days == 30
assert forecast.predicted_units == Decimal("100.000")
assert forecast.lower_bound <= forecast.predicted_units
assert forecast.upper_bound >= forecast.predicted_units

print("Forecast logic test passed!")
