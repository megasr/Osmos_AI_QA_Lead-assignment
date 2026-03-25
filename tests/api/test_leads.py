import requests

BASE_URL = "https://v0-lead-manager-app.vercel.app/api"


#GET /api/leads (Paginated)

def test_get_leads_with_valid_token(headers):
    r = requests.get(f"{BASE_URL}/leads", headers=headers)
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True
    assert "leads" in body
    assert isinstance(body["leads"], list)

def test_get_leads_without_token():
    r = requests.get(f"{BASE_URL}/leads")
    assert r.status_code in [401, 403]

def test_get_leads_pagination(headers):
    r = requests.get(f"{BASE_URL}/leads?page=2", headers=headers)
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True
    assert "leads" in body
    assert isinstance(body["leads"], list)
    assert "page" in body and body["page"] == 2

# POST /api/leads (Create Lead)


def test_create_lead_success(headers):
    payload = {
        "name": "Pytest User",
        "email": "pytestuser@gmail.com",
        "priority": "Medium",
        "status": "New",
        "isQualified": False,
        "emailOptIn": False,
        "notes": "Created via pytest"
    }
    r = requests.post(f"{BASE_URL}/leads", json=payload, headers=headers)
    assert r.status_code in [200, 201]

def test_create_lead_invalid_email(headers):
    payload = {
        "name": "Invalid Email User",
        "email": "not-an-email",
        "priority": "High",
        "status": "New",
        "isQualified": False,
        "emailOptIn": False,
        "notes": "Invalid email format"
    }
    r = requests.post(f"{BASE_URL}/leads", json=payload, headers=headers)
    assert r.status_code == 400

def test_create_lead_missing_fields(headers):
    payload = {
        "name": "",
        "email": ""
    }
    r = requests.post(f"{BASE_URL}/leads", json=payload, headers=headers)
    assert r.status_code == 400

def test_create_lead_duplicate(headers):
    payload = {
        "name": "Duplicate User",
        "email": "duplicate@gmail.com",
        "priority": "Medium",
        "status": "New",
        "isQualified": False,
        "emailOptIn": False,
        "notes": "Duplicate test"
    }

    r1 = requests.post(f"{BASE_URL}/leads", json=payload, headers=headers)
    assert r1.status_code in [200, 201]


    r2 = requests.post(f"{BASE_URL}/leads", json=payload, headers=headers)
    assert r2.status_code in [400, 409]

def test_create_lead_without_token():
    payload = {
        "name": "Unauthorized User",
        "email": "unauth@gmail.com",
        "priority": "Low",
        "status": "New",
        "isQualified": False,
        "emailOptIn": False,
        "notes": "Attempt without token"
    }
    r = requests.post(f"{BASE_URL}/leads", json=payload)
    assert r.status_code in [401, 403]
