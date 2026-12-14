from fastapi import FastAPI
from pydantic import BaseModel

from predictor import predict_pass

app = FastAPI(
    title="Student Pass Prediction API",
    description="Predicts whether a student is likely to pass based on study hours.",
    version="1.0.0",
)


class PredictionRequest(BaseModel):
    study_hours: float


class PredictionResponse(BaseModel):
    study_hours: float
    prediction: str


@app.get("/")
def health_check() -> dict[str, str]:
    """Return basic service health status."""
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest) -> PredictionResponse:
    """Predict student pass outcome from study hours."""
    prediction = predict_pass(request.study_hours)
    return PredictionResponse(
        study_hours=request.study_hours,
        prediction=prediction,
    )
