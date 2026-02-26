from fastapi import FastAPI
from pydantic import BaseModel
from .main import recommend_crop

class CropRecommendationRequest(BaseModel):
    N: float
    P: float
    K: float
    temperature: float
    humidity: float
    ph: float
    rainfall: float

app = FastAPI()

@app.post("/predict")
def predict(request: CropRecommendationRequest) -> dict:
    pred = recommend_crop(request.N, request.P, request.K, request.temperature, request.humidity, request.ph, request.rainfall)
    return {"suitable_crop": pred}