
from marketpulse.application.use_cases.list_replenishments import (
    ListReplenishmentsUseCase,
)
from marketpulse.infrastructure.database.session import SessionLocal
from marketpulse.infrastructure.repositories.replenishment_repository import (
    SQLAlchemyReplenishmentRepository,
)


def test_replenishment_query_integration() -> None:
    with SessionLocal() as session:
        repository = SQLAlchemyReplenishmentRepository(session)

        use_case = ListReplenishmentsUseCase(repository)

        # 1. List all replenishments
        replenishments = use_case.execute()

        assert isinstance(replenishments, list)

        print(f"Total replenishments: {len(replenishments)}")

        if not replenishments:
            raise AssertionError(
                "No replenishment records found. "
                "Run the replenishment generation script first."
            )

        # 2. Validate the first record
        replenishment = replenishments[0]

        assert replenishment.id is not None
        assert replenishment.forecast is not None
        assert replenishment.inventory is not None

        print("\nLatest replenishment:")
        print(f"ID: {replenishment.id}")
        print(f"Demand: {replenishment.forecasted_demand}")
        print(f"Available stock: {replenishment.available_quantity}")
        print(f"Minimum stock: {replenishment.minimum_stock}")
        print(f"Recommended quantity: {replenishment.recommended_quantity}")
        print(f"Status: {replenishment.status}")

        # 3. Filter by status
        filtered = use_case.execute(
            status=replenishment.status
        )

        assert isinstance(filtered, list)

        assert all(
            item.status == replenishment.status
            for item in filtered
        )

        print(
            f"\nRecords with status "
            f"'{replenishment.status}': {len(filtered)}"
        )

        # 4. Search by ID
        found = use_case.execute(
            replenishment_id=replenishment.id
        )

        assert found is not None
        assert found.id == replenishment.id

        print("\nSearch by ID: success")
        print("PostgreSQL integration: success")


if __name__ == "__main__":
    test_replenishment_query_integration()