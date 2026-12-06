import pytest
from app import app, users

@pytest.fixture()
def client():
    app.config["TESTING"] = True
    users.clear()
    users[1] = {"id": 1, "name": "Demo User", "email": "demo@example.com"}
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_login_success(client):
    response = client.post("/api/login", json={
        "email": "tester@example.com", "password": "Test@123"
    })
    assert response.status_code == 200
    assert response.json["success"] is True

def test_login_invalid_password(client):
    response = client.post("/api/login", json={
        "email": "tester@example.com", "password": "wrong"
    })
    assert response.status_code == 401

def test_login_missing_fields(client):
    response = client.post("/api/login", json={"email": "tester@example.com"})
    assert response.status_code == 400

def test_create_user(client):
    response = client.post("/api/users", json={
        "name": "Asha Patel", "email": "asha@example.com"
    })
    assert response.status_code == 201
    assert response.json["user"]["name"] == "Asha Patel"

def test_create_user_invalid_email(client):
    response = client.post("/api/users", json={
        "name": "Asha", "email": "not-an-email"
    })
    assert response.status_code == 400

def test_duplicate_email(client):
    response = client.post("/api/users", json={
        "name": "Duplicate", "email": "demo@example.com"
    })
    assert response.status_code == 409

def test_get_missing_user(client):
    response = client.get("/api/users/999")
    assert response.status_code == 404

def test_delete_user(client):
    response = client.delete("/api/users/1")
    assert response.status_code == 200
    assert client.get("/api/users/1").status_code == 404
