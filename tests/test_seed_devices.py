from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.device import Device
from scripts.seed_devices import seed_devices


def test_seed_is_idempotent(db_session: Session) -> None:
    assert seed_devices(db_session) == (15, 0)
    assert seed_devices(db_session) == (0, 15)
    assert db_session.scalar(select(func.count()).select_from(Device)) == 15


def test_seed_preserves_original_and_matching_records(db_session: Session) -> None:
    original = Device(
        device_id="original-device",
        device_name="Original Gateway",
        device_type="gateway",
        ip_address="198.51.100.10",
        status="offline",
    )
    matching_demo = Device(
        device_id="existing-router",
        device_name="Existing Router Name",
        device_type="router",
        ip_address="192.168.60.11",
        status="offline",
    )
    db_session.add_all([original, matching_demo])
    db_session.commit()

    assert seed_devices(db_session) == (14, 1)

    assert db_session.get(Device, "original-device") is not None
    existing = db_session.get(Device, "existing-router")
    assert existing is not None
    assert existing.device_name == "Existing Router Name"
    assert existing.status == "offline"
    assert db_session.scalar(select(func.count()).select_from(Device)) == 16
