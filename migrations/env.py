
from logging.config import fileConfig

from alembic import context

from marketpulse.infrastructure.database.base import Base
from marketpulse.infrastructure.database.session import engine

# Importa os modelos para registrá-los no metadata do SQLAlchemy
from marketpulse.infrastructure.database.models import (
    listing,
    marketplace,
    product,
)

# Configuração do Alembic
config = context.config

# Configuração de logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata utilizado pelo autogenerate
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """
    Executa migrations em modo offline.
    """
    context.configure(
        url=engine.url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    Executa migrations em modo online.
    """
    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
