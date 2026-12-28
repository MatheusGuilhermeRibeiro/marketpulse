
from datetime import date, timedelta
import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from marketpulse.application.services.forecasting_service import (
    ForecastingService,
)
from marketpulse.infrastructure.database.models.forecast import Forecast
from marketpulse.infrastructure.database.models.product_metric import (
    ProductMetric,
)


class GenerateForecastUseCase:
    """
    Retrieves historical metrics, calculates demand
    and persists a forecast for a marketplace listing.
    """

    def __init__(
        self,
        forecasting_service: ForecastingService | None = None,
    ) -> None:
        self.forecasting_service = (
            forecasting_service or ForecastingService()
        )

    def execute(
        self,
        session: Session,
        listing_id: uuid.UUID,
        horizon_days: int,
        reference_date: date,
    ) -> Forecast:
        start_date = reference_date - timedelta(days=27)

        statement = (
            select(ProductMetric)
            .where(
                ProductMetric.listing_id == listing_id,
                ProductMetric.metric_date >= start_date,
                ProductMetric.metric_date <= reference_date,
            )
            .order_by(ProductMetric.metric_date)
        )

        metrics = session.scalars(statement).all()

        if not metrics:
            raise ValueError(
                "No historical metrics found for this listing."
            )

        daily_sales = [
            (metric.metric_date, metric.units_sold)
            for metric in metrics
        ]

        predicted_units = (
            self.forecasting_service.forecast_demand(
                daily_sales=daily_sales,
                horizon_days=horizon_days,
                reference_date=reference_date,
            )
        )

        forecast = Forecast(
            listing_id=listing_id,
            horizon_days=horizon_days,
            target_start_date=reference_date + timedelta(days=1),
            target_end_date=(
                reference_date + timedelta(days=horizon_days)
            ),
            predicted_units=predicted_units,
            model_name="weighted_moving_average",
            model_version="1.0",
        )

        try:
            session.add(forecast)
            session.commit()
            session.refresh(forecast)

        except Exception:
            session.rollback()
            raise

        return forecast
