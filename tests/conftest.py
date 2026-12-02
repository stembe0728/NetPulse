from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.models.device import Device

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(db_session: Session) -> Generator[TestClient, None, None]:
    def override_get_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def populated_session(db_session: Session) -> Session:
    records = [
        Device(device_id=f"device-{index:02d}", device_name=name, device_type=device_type, ip_address=ip, status=status)
        for index, (name, device_type, ip, status) in enumerate(
            [
                ("Zulu Server", "server", "10.0.0.09", "offline"),
                ("Cisco Core", "router", "10.0.0.02", "online"),
                ("Branch Router", "router", "10.0.0.06", "offline"),
                ("Access Switch", "switch", "10.0.0.01", "online"),
                ("Cisco Edge", "switch", "10.0.0.08", "online"),
                ("App Server", "server", "10.0.0.05", "online"),
                ("Lab Router", "router", "10.0.0.04", "online"),
                ("Backup Node", "server", "10.0.0.07", "offline"),
                ("Floor Switch", "switch", "10.0.0.03", "online"),
                ("CISCO Monitor", "server", "192.168.1.20", "offline"),
                ("Remote Router", "router", "10.0.0.10", "online"),
                ("Core Switch", "switch", "10.0.0.11", "offline"),
            ]
        )
    ]
    db_session.add_all(records)
    db_session.commit()
    return db_session


@pytest.fixture
def populated_client(client: TestClient, populated_session: Session) -> TestClient:
    return client
