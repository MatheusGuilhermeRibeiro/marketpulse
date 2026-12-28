
from datetime import date, timedelta
from decimal import Decimal

import pandas as pd


class ForecastingService:
    """
    Statistical demand forecasting using a weighted moving average.
    """

    WINDOW_DAYS = 28

    WEEKLY_WEIGHTS = [1, 2, 3, 4]

    ALLOWED_HORIZONS = {30, 60}

    def forecast_demand(
        self,
        daily_sales: list[tuple[date, int]],
        horizon_days: int,
        reference_date: date,
    ) -> Decimal:
        """
        Forecast total demand for a future period.

        daily_sales:
            List of (sale_date, units_sold) tuples.

        horizon_days:
            Forecast horizon. Currently supports 30 or 60 days.

        reference_date:
            Last date included in the historical window.
        """

        if horizon_days not in self.ALLOWED_HORIZONS:
            raise ValueError(
                "Forecast horizon must be 30 or 60 days."
            )

        if not daily_sales:
            raise ValueError(
                "At least one historical sales record is required."
            )

        for sale_date, units_sold in daily_sales:
            if not isinstance(units_sold, int) or isinstance(units_sold, bool):
                raise ValueError(
                    "Units sold must be an integer."
                )

            if units_sold < 0:
                raise ValueError(
                    "Units sold cannot be negative."
                )

            if sale_date > reference_date:
                raise ValueError(
                    "Historical sales cannot be after the reference date."
                )

        start_date = reference_date - timedelta(
            days=self.WINDOW_DAYS - 1
        )

        sales_by_date = pd.DataFrame(
            daily_sales,
            columns=["sale_date", "units_sold"],
        )

        sales_by_date["sale_date"] = pd.to_datetime(
            sales_by_date["sale_date"]
        )

        sales_by_date = (
            sales_by_date
            .groupby("sale_date")["units_sold"]
            .sum()
        )

        date_range = pd.date_range(
            start=start_date,
            end=reference_date,
            freq="D",
        )

        sales_by_date = sales_by_date.reindex(
            date_range,
            fill_value=0,
        )

        weekly_averages = []

        for week in range(4):
            week_start = week * 7
            week_end = week_start + 7

            weekly_sales = sales_by_date.iloc[
                week_start:week_end
            ]

            weekly_average = weekly_sales.mean()

            weekly_averages.append(
                Decimal(str(weekly_average))
            )

        total_weight = sum(self.WEEKLY_WEIGHTS)

        weighted_daily_average = sum(
            average * weight
            for average, weight in zip(
                weekly_averages,
                self.WEEKLY_WEIGHTS,
            )
        ) / Decimal(total_weight)

        predicted_units = (
            weighted_daily_average
            * Decimal(horizon_days)
        )

        return predicted_units.quantize(
            Decimal("0.001")
        )
