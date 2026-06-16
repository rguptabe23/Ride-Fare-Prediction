from datetime import datetime
from fastapi import APIRouter

from app.schemas.prediction import PredictionRequest
from app.services.ml_service import predict_fare

router = APIRouter(
    prefix="/prediction",
    tags=["Prediction"]
)

@router.post("/")
def predict(request: PredictionRequest):

    now = datetime.now()

    data = {
        "distance": request.distance,
        "passenger_count": request.passenger_count,
        "hour": now.hour,
        "day": now.day,
        "month": now.month,
        "weekday": now.weekday()
    }

    fare = predict_fare(data)

    return {
        "predicted_fare": fare
    }