from typing import Literal
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from marketpulse.application.use_cases.list_replenishments import (
    ListReplenishmentsUseCase,
)
from marketpulse.infrastructure.repositories.replenishment_repository import (
    SQLAlchemyReplenishmentRepository,
)
from marketpulse.presentation.api.dependencies import get_db
from marketpulse.presentation.schemas.replenishment import (
    ReplenishmentResponse,
)

router = APIRouter(
    prefix="/replenishments",
    tags=["Replenishments"],
)

ReplenishmentStatus = Literal[
    "pending",
    "recommended",
    "no_replenishment",
]


@router.get(
    "",
    response_model=list[ReplenishmentResponse],
)
def list_replenishments(
    status: ReplenishmentStatus | None = Query(default=None),
    session: Session = Depends(get_db),
):
    repository = SQLAlchemyReplenishmentRepository(session)
    use_case = ListReplenishmentsUseCase(repository)

    result = use_case.execute(status=status)

    return result


@router.get(
    "/{replenishment_id}",
    response_model=ReplenishmentResponse,
)
def get_replenishment(
    replenishment_id: UUID,
    session: Session = Depends(get_db),
):
    repository = SQLAlchemyReplenishmentRepository(session)
    use_case = ListReplenishmentsUseCase(repository)

    result = use_case.execute(
        replenishment_id=replenishment_id
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Replenishment not found.",
        )

    return result