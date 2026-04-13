import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

HEADERS = {"x-api-key": "reqres-free-v1"}
# =========================
# GET REQUEST TESTS
# =========================
def test_get_users_positive():
    response = requests.get(f"{BASE_URL}/users")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_users_negative():
    response = requests.get(f"{BASE_URL}/users/9999")
    assert response.status_code == 404

# =========================
# POST REQUEST TESTS
# =========================
def test_create_user_positive():
    payload = {"name": "Madhu", "job": "QA Engineer"}
    response = requests.post(f"{BASE_URL}/users", json=payload, headers=HEADERS)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Madhu"
    assert data["job"] == "QA Engineer"
    assert "id" in data


def test_create_user_negative():
    payload = {}  # missing required fields
    response = requests.post(f"{BASE_URL}/users", json=payload, headers=HEADERS)
    assert response.status_code in [201, 400]  # API may still allow


# =========================
# PUT REQUEST TESTS
# =========================


def test_update_user_positive():
    payload = {"name": "Madhu Updated", "job": "Senior QA"}
    response = requests.put(f"{BASE_URL}/users/2", json=payload, headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Madhu Updated"
    assert data["job"] == "Senior QA"


def test_update_user_negative():
    payload = {}
    response = requests.put(f"{BASE_URL}/users/2", json=payload, headers=HEADERS)
    assert response.status_code == 200


# =========================
# DELETE REQUEST TESTS
# =========================


def test_delete_user_positive():
    response = requests.delete(f"{BASE_URL}/users/2")
    assert response.status_code == 200


def test_delete_user_negative():
    response = requests.delete(f"{BASE_URL}/users/999")
    assert response.status_code == 200