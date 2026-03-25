import pytest
import requests

BASE_URL = "https://v0-lead-manager-app.vercel.app/api"

@pytest.fixture(scope="session")
def valid_token():
    payload = {"email": "admin@company.com", "password": "Admin@123"}
    r = requests.post(f"{BASE_URL}/login", json=payload)
    assert r.status_code == 200
    return r.json()["token"]

@pytest.fixture
def headers(valid_token):
    return {"Authorization": f"Bearer {valid_token}", "Content-Type": "application/json"}
