import requests

BASE_URL = "https://v0-lead-manager-app.vercel.app/api"

def test_login_success():
    payload = {"email": "admin@company.com", "password": "Admin@123"}
    r = requests.post(f"{BASE_URL}/login", json=payload)
    assert r.status_code == 200
    assert r.json()["success"] is True
    assert "token" in r.json()

def test_login_invalid():
    payload = {"email": "wrong@company.com", "password": "WrongPass"}
    r = requests.post(f"{BASE_URL}/login", json=payload)
    assert r.status_code in [401, 403]
