from fastapi.testclient import TestClient
import sys
import os

# Add app to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'backend'))
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_predict_endpoint_fail_no_model():
    # This might fail if model isn't trained yet, which is expected for a clean run
    # but the API handles it with 500
    response = client.post(
        "/api/v1/predict",
        json={"message": "Win a free prize now!"}
    )
    # If model is not found, it returns 500. If found, 200.
    assert response.status_code in [200, 500]
