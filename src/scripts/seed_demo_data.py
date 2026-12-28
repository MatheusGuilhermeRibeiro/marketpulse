
from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import select

from marketpulse.infrastructure.database.session import SessionLocal
from marketpulse.infrastructure.database.models import (
    Inventory,
    Listing,
    Marketplace,
    Product,
    ProductMetric,
)


def seed_demo_data() -> None:
    reference_date = date.today()

    with SessionLocal() as session:
        try:
            # 1. Marketplace
            marketplace = session.scalar(
                select(Marketplace).where(
                    Marketplace.code == "DEMO"
                )
            )

            if marketplace is None:
                marketplace = Marketplace(
                    name="Marketplace Demonstration",
                    code="DEMO",
                    is_active=True,
                )
                session.add(marketplace)
                session.flush()

            # 2. Product
            product = session.scalar(
                select(Product).where(
                    Product.sku == "MP-DEMO-001"
                )
            )

            if product is None:
                product = Product(
                    sku="MP-DEMO-001",
                    name="Produto Demonstrativo",
                    description="Produto para testes do MarketPulse",
                    brand="MarketPulse",
                    category="Demonstration",
                    is_active=True,
                )
                session.add(product)
                session.flush()

            # 3. Listing
            listing = session.scalar(
                select(Listing).where(
                    Listing.marketplace_id == marketplace.id,
                    Listing.external_id == "DEMO-LISTING-001",
                )
            )

            if listing is None:
                listing = Listing(
                    product_id=product.id,
                    marketplace_id=marketplace.id,
                    external_id="DEMO-LISTING-001",
                    title="Produto Demonstrativo - Anúncio",
                    price=Decimal("89.90"),
                    currency="BRL",
                    status="active",
                )
                session.add(listing)
                session.flush()

            # 4. Inventory
            inventory = session.scalar(
                select(Inventory).where(
                    Inventory.product_id == product.id,
                    Inventory.location_code == "DEMO_WAREHOUSE",
                )
            )

            if inventory is None:
                inventory = Inventory(
                    product_id=product.id,
                    location_code="DEMO_WAREHOUSE",
                    quantity_on_hand=200,
                    quantity_reserved=15,
                    minimum_stock=30,
                )
                session.add(inventory)
            else:
                inventory.quantity_on_hand = 200
                inventory.quantity_reserved = 15
                inventory.minimum_stock = 30

            # 5. Historical metrics
            weekly_quantities = [2, 3, 4, 5]

            for day_offset in range(28):
                week_index = day_offset // 7

                metric_date = (
                    reference_date
                    - timedelta(days=27 - day_offset)
                )

                units_sold = weekly_quantities[week_index]

                visits = 100 + (day_offset * 3)

                revenue = (
                    Decimal(units_sold)
                    * Decimal("89.90")
                )

                metric = session.scalar(
                    select(ProductMetric).where(
                        ProductMetric.listing_id == listing.id,
                        ProductMetric.metric_date == metric_date,
                    )
                )

                if metric is None:
                    metric = ProductMetric(
                        listing_id=listing.id,
                        metric_date=metric_date,
                        visits=visits,
                        units_sold=units_sold,
                        revenue=revenue,
                    )
                    session.add(metric)
                else:
                    metric.visits = visits
                    metric.units_sold = units_sold
                    metric.revenue = revenue

            session.commit()

            print("Demo data successfully created!")
            print(f"Marketplace: {marketplace.name}")
            print(f"Product SKU: {product.sku}")
            print(f"Listing ID: {listing.id}")
            print(f"Historical period: 28 days")
            print(f"Inventory available: {inventory.quantity_on_hand - inventory.quantity_reserved}")

        except Exception:
            session.rollback()
            raise


if __name__ == "__main__":
    seed_demo_data()