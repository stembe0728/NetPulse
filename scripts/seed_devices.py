import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from sqlalchemy.orm import Session  # noqa: E402

from app.database import Base, SessionLocal, engine  # noqa: E402
from app.models.device import Device  # noqa: E402
from app.repositories.device_repository import DeviceRepository  # noqa: E402

DEMO_DEVICES = [
    {"device_name": "Cisco-Core-Router-01", "device_type": "router", "ip_address": "192.168.60.11", "status": "online"},
    {"device_name": "Branch-Router-02", "device_type": "router", "ip_address": "192.168.60.12", "status": "offline"},
    {"device_name": "Office-Router-03", "device_type": "router", "ip_address": "192.168.60.13", "status": "online"},
    {"device_name": "Edge-Router-04", "device_type": "router", "ip_address": "192.168.60.14", "status": "online"},
    {"device_name": "Lab-Router-05", "device_type": "router", "ip_address": "192.168.60.15", "status": "offline"},
    {"device_name": "Cisco-Edge-Switch-01", "device_type": "switch", "ip_address": "10.20.60.21", "status": "online"},
    {"device_name": "Floor-Switch-02", "device_type": "switch", "ip_address": "10.20.60.22", "status": "online"},
    {"device_name": "Branch-Switch-03", "device_type": "switch", "ip_address": "10.20.60.23", "status": "offline"},
    {"device_name": "Lab-Switch-04", "device_type": "switch", "ip_address": "10.20.60.24", "status": "online"},
    {"device_name": "Access-Switch-05", "device_type": "switch", "ip_address": "10.20.60.25", "status": "online"},
    {"device_name": "App-Server-01", "device_type": "server", "ip_address": "172.16.60.31", "status": "online"},
    {"device_name": "Database-Server-02", "device_type": "server", "ip_address": "172.16.60.32", "status": "online"},
    {"device_name": "Backup-Server-03", "device_type": "server", "ip_address": "172.16.60.33", "status": "offline"},
    {"device_name": "File-Server-04", "device_type": "server", "ip_address": "172.16.60.34", "status": "online"},
    {"device_name": "Monitoring-Server-05", "device_type": "server", "ip_address": "172.16.60.35", "status": "online"},
]


def seed_devices(session: Session) -> tuple[int, int]:
    inserted = 0
    skipped = 0

    with session.begin():
        for record in DEMO_DEVICES:
            if DeviceRepository.get_by_ip(session, record["ip_address"]) is not None:
                skipped += 1
                continue
            session.add(Device(**record))
            inserted += 1

    return inserted, skipped


def main() -> None:
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    try:
        inserted, skipped = seed_devices(session)
    finally:
        session.close()
    print(f"Inserted: {inserted}")
    print(f"Skipped: {skipped}")


if __name__ == "__main__":
    main()
