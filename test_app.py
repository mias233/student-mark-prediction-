from fastapi.testclient import TestClient

from main import app
from predictor import predict_pass

client = TestClient(app)


def test_predict_pass_logic():
    assert predict_pass(5) == "Pass"
    assert predict_pass(7.5) == "Pass"
    assert predict_pass(4.9) == "Needs Improvement"
    assert predict_pass(2) == "Needs Improvement"
    assert predict_pass(1) == "Probability of Failing"
    assert predict_pass(0.5) == "Probability of Failing"
    assert predict_pass(0) == "Probability of Failing"


def test_predict_endpoint_pass():
    response = client.post("/predict", json={"study_hours": 5})
    assert response.status_code == 200
    assert response.json() == {"study_hours": 5.0, "prediction": "Pass"}


def test_predict_endpoint_needs_improvement():
    response = client.post("/predict", json={"study_hours": 2})
    assert response.status_code == 200
    assert response.json() == {"study_hours": 2.0, "prediction": "Needs Improvement"}


def test_predict_endpoint_probability_of_failing():
    response = client.post("/predict", json={"study_hours": 1})
    assert response.status_code == 200
    assert response.json() == {"study_hours": 1.0, "prediction": "Probability of Failing"}


def test_predict_endpoint_invalid_input():
    response = client.post("/predict", json={"study_hours": "abc"})
    assert response.status_code == 422
