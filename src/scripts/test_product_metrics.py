
import uuid
from datetime import date
from decimal import Decimal

from marketpulse.infrastructure.database.models.product_metric import (
    ProductMetric,
)


metric = ProductMetric(
    listing_id=uuid.uuid4(),
    metric_date=date(2026, 12, 24),
    visits=1500,
    units_sold=120,
    revenue=Decimal("10800.00"),
)

print(f"Visitas: {metric.visits}")
print(f"Unidades vendidas: {metric.units_sold}")
print(f"Receita: R$ {metric.revenue}")
print(f"Conversão: {metric.conversion_rate}%")

assert metric.conversion_rate == Decimal("8.0")

metric_without_visits = ProductMetric(
    listing_id=uuid.uuid4(),
    metric_date=date(2026, 12, 24),
    visits=0,
    units_sold=0,
    revenue=Decimal("0.00"),
)

assert metric_without_visits.conversion_rate is None

print("Product metrics logic test passed!")
