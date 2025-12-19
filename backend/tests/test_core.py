import pytest
import torch
from fastapi.testclient import TestClient
from app.main import app
from app.model import SimpleANN

client = TestClient(app)

def test_model_structure():
    model = SimpleANN(input_size=10, hidden_size=20, output_size=1)
    assert model.fc1.in_features == 10
    assert model.fc1.out_features == 20
    assert model.output_layer.out_features == 1

def test_model_forward():
    model = SimpleANN()
    input_data = torch.randn(1, 10)
    output = model(input_data)
    assert output.shape == (1, 1)
    assert 0.0 <= output.item() <= 1.0

def test_api_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_api_predict_success():
    payload = {"features": [0.1] * 10}
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert "confidence" in data
    assert 0.0 <= data["prediction"] <= 1.0

def test_api_predict_invalid_shape():
    payload = {"features": [0.1, 0.2]} # Only 2 features, need 10
    response = client.post("/predict", json=payload)
    assert response.status_code == 400
