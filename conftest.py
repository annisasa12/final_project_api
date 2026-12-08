import pytest
from client.airport_client import AirportClient
from data.payload_data import PayloadData

@pytest.fixture(scope="session")
def client():
    return AirportClient()

@pytest.fixture(scope="session")
def auth_token(client):
    res = client.generate_token(PayloadData.VALID_EMAIL, PayloadData.VALID_PASSWORD)
    assert res.status_code == 200, f"Gagal generate token: {res.text}"
    return res.json()["token"]