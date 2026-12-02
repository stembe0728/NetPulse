from sqlalchemy.orm import Session

from app.models.device import Device
from app.repositories.device_repository import DeviceRepository


class DeviceService:
    @staticmethod
    def list_devices(
        session: Session,
        *,
        status: str | None = None,
        device_type: str | None = None,
        search: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[Device]:
        return DeviceRepository.list_devices(
            session,
            status=status,
            device_type=device_type,
            search=search,
            limit=limit,
            offset=offset,
        )
