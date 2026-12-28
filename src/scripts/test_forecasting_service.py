
from datetime import date, timedelta
from decimal import Decimal

from marketpulse.application.services.forecasting_service import (
    ForecastingService,
)


service = ForecastingService()

reference_date = date(2026, 12, 24)

daily_sales = []

# Semana mais antiga: 2 unidades por dia.
# Terceira semana: 3 unidades por dia.
# Segunda semana: 4 unidades por dia.
# Semana mais recente: 5 unidades por dia.

weekly_quantities = [2, 3, 4, 5]

for day_offset in range(28):
    week_index = day_offset // 7

    sale_date = (
        reference_date
        - timedelta(days=27 - day_offset)
    )

    daily_sales.append(
        (sale_date, weekly_quantities[week_index])
    )

forecast_30 = service.forecast_demand(
    daily_sales=daily_sales,
    horizon_days=30,
    reference_date=reference_date,
)

forecast_60 = service.forecast_demand(
    daily_sales=daily_sales,
    horizon_days=60,
    reference_date=reference_date,
)

print(f"Previsão de 30 dias: {forecast_30}")
print(f"Previsão de 60 dias: {forecast_60}")

assert forecast_30 == Decimal("120.000")
assert forecast_60 == Decimal("240.000")

print("Forecasting service test passed!")
