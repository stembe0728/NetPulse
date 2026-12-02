import logging
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.device import DeviceResponse
from app.services.device_service import DeviceService

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/devices", response_model=list[DeviceResponse])
def list_devices(
    status: Annotated[str | None, Query()] = None,
    device_type: Annotated[str | None, Query()] = None,
    search: Annotated[str | None, Query()] = None,
    limit: Annotated[int | None, Query(ge=1, le=100)] = None,
    offset: Annotated[int | None, Query(ge=0)] = None,
    session: Session = Depends(get_db),
) -> list[DeviceResponse]:
    logger.info(
        "Listing devices status=%s device_type=%s search=%s limit=%s offset=%s",
        status,
        device_type,
        search,
        limit,
        offset,
    )
    return DeviceService.list_devices(
        session,
        status=status,
        device_type=device_type,
        search=search,
        limit=limit,
        offset=offset,
    )
