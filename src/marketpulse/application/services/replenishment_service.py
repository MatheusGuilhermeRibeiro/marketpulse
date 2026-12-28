
from decimal import Decimal, ROUND_CEILING

from marketpulse.infrastructure.database.models.forecast import Forecast
from marketpulse.infrastructure.database.models.inventory import Inventory
from marketpulse.infrastructure.database.models.replenishment import Replenishment


class ReplenishmentService:
    """
    Calculates inventory replenishment recommendations
    based on forecasted demand and available stock.
    """

    def calculate_replenishment(
        self,
        forecast: Forecast,
        inventory: Inventory,
    ) -> Replenishment:
        forecasted_demand = Decimal(str(forecast.predicted_units))
        available_quantity = inventory.available_quantity
        minimum_stock = inventory.minimum_stock

        if forecasted_demand < 0:
            raise ValueError(
                "Forecasted demand cannot be negative."
            )

        if available_quantity < 0:
            raise ValueError(
                "Available inventory cannot be negative."
            )

        if minimum_stock < 0:
            raise ValueError(
                "Minimum stock cannot be negative."
            )

        recommended_quantity = max(
            0,
            int(
                (
                    forecasted_demand
                    + Decimal(minimum_stock)
                    - Decimal(available_quantity)
                ).to_integral_value(rounding=ROUND_CEILING)
            ),
        )

        status = (
            "recommended"
            if recommended_quantity > 0
            else "no_replenishment"
        )

        return Replenishment(
            forecast_id=forecast.id,
            inventory_id=inventory.id,
            forecasted_demand=forecasted_demand,
            available_quantity=available_quantity,
            minimum_stock=minimum_stock,
            recommended_quantity=recommended_quantity,
            status=status,
        )