from sqlalchemy import text

from marketpulse.infrastructure.database.session import engine


def check_database_connection() -> None:
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT version()")
            )

            database_version = result.scalar_one()

            print("Database connection successful!")
            print(database_version)

    except Exception as error:
        print(f"Database connection failed: {error}")
        raise

    finally:
        engine.dispose()


if __name__ == "__main__":
    check_database_connection()