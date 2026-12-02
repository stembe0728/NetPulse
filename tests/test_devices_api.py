import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.device import Device


def payload(client: TestClient, query: str = "") -> list[dict[str, str]]:
    response = client.get(f"/devices{query}")
    assert response.status_code == 200
    return response.json()


def test_get_all_devices(populated_client: TestClient) -> None:
    assert len(payload(populated_client)) == 12


def test_status_filters(populated_client: TestClient) -> None:
    assert {device["status"] for device in payload(populated_client, "?status=online")} == {"online"}
    assert {device["status"] for device in payload(populated_client, "?status=offline")} == {"offline"}


def test_device_type_filter(populated_client: TestClient) -> None:
    routers = payload(populated_client, "?device_type=router")
    assert len(routers) == 4
    assert all(device["device_type"] == "router" for device in routers)


def test_search_matches_name_and_ip(populated_client: TestClient) -> None:
    assert {device["device_name"] for device in payload(populated_client, "?search=Cisco")} == {
        "Cisco Core",
        "Cisco Edge",
        "CISCO Monitor",
    }
    assert [device["ip_address"] for device in payload(populated_client, "?search=192.168.1.20")] == [
        "192.168.1.20"
    ]


def test_sorting_happens_before_pagination(populated_client: TestClient) -> None:
    all_ids = [device["device_id"] for device in payload(populated_client)]
    page_ids = [device["device_id"] for device in payload(populated_client, "?limit=5&offset=5")]
    assert all_ids == sorted(all_ids)
    assert page_ids == all_ids[5:10]


def test_combined_filters(populated_client: TestClient) -> None:
    devices = payload(populated_client, "?status=online&device_type=router&limit=2&offset=0")
    assert len(devices) == 2
    assert all(device["status"] == "online" and device["device_type"] == "router" for device in devices)


def test_offset_without_limit_uses_default_page_size(populated_session: Session, client: TestClient) -> None:
    existing = populated_session.scalar(select(Device))
    assert existing is not None
    for index in range(12, 110):
        populated_session.add(
            Device(
                device_id=f"device-{index:03d}",
                device_name=f"Extra {index}",
                device_type="server",
                ip_address=f"10.10.{index // 250}.{index % 250}",
                status="online",
            )
        )
    populated_session.commit()
    assert len(payload(client, "?offset=5")) == 100


@pytest.mark.parametrize("query", ["?limit=101", "?limit=0", "?offset=-1"])
def test_invalid_pagination_returns_422(populated_client: TestClient, query: str) -> None:
    assert populated_client.get(f"/devices{query}").status_code == 422


def test_empty_results_return_list(populated_client: TestClient) -> None:
    assert payload(populated_client, "?search=does-not-exist") == []


def test_request_id_is_preserved(populated_client: TestClient) -> None:
    response = populated_client.get("/devices", headers={"X-Request-ID": "trace-123"})
    assert response.headers["X-Request-ID"] == "trace-123"
