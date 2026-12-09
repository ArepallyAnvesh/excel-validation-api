
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# Test 1: Home API
def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Excel Validation API is running"
    }


# Test 2: Database connection API
def test_database_connection():

    response = client.get("/db-check")

    assert response.status_code == 200

    assert response.json() == {
        "message": "MySQL connected successfully"
    }


# Test 3: Get all uploads
def test_get_uploads():

    response = client.get("/uploads")

    assert response.status_code == 200

    assert "total_uploads" in response.json()
    assert "uploads" in response.json()


# Test 4: Validation summary
def test_validation_summary():

    response = client.get("/validation-summary")

    assert response.status_code == 200

    data = response.json()

    assert "total_records" in data
    assert "valid_records" in data
    assert "invalid_records" in data
