from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from predictor import predict_landslide
import os

app = FastAPI(title="Kodagu Landslide Early Warning System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "service": "Kodagu Landslide ML API"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/predict")
def predict(lat: float, lon: float):
    # Validate Kodagu bounds
    if not (11.9 <= lat <= 12.9 and 75.3 <= lon <= 76.2):
        raise HTTPException(
            status_code=400,
            detail="Coordinates are outside Kodagu district bounds (lat: 11.9–12.9, lon: 75.3–76.2)"
        )
    try:
        result = predict_landslide(lat, lon)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
