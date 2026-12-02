from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.config import DEFAULT_PAGE_SIZE
from app.models.device import Device


class DeviceRepository:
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
        statement = select(Device)

        if status is not None:
            statement = statement.where(Device.status == status.lower())
        if device_type is not None:
            statement = statement.where(Device.device_type == device_type.lower())
        if search is not None:
            term = f"%{search.strip()}%"
            statement = statement.where(
                or_(
                    Device.device_name.ilike(term),
                    Device.ip_address.ilike(term),
                )
            )

        statement = statement.order_by(Device.device_id)
        if offset is not None and limit is None:
            limit = DEFAULT_PAGE_SIZE
        if limit is not None:
            statement = statement.limit(limit).offset(offset or 0)

        return list(session.scalars(statement))

    @staticmethod
    def get_by_ip(session: Session, ip_address: str) -> Device | None:
        return session.scalar(select(Device).where(Device.ip_address == ip_address))
