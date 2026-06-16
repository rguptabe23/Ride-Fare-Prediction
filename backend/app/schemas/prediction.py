from pydantic import BaseModel

class PredictionRequest(BaseModel):
    distance: float
    passenger_count: int