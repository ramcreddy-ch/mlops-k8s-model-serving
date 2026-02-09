"""
Model Serving Server

FastAPI-based model server for Kubernetes deployment.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import numpy as np
import logging
import os

from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Model Server",
    description="Kubernetes-native ML model serving",
    version="1.0.0",
)

# Prometheus metrics
PREDICTIONS_TOTAL = Counter(
    "predictions_total",
    "Total predictions made",
)

PREDICTION_LATENCY = Histogram(
    "prediction_latency_seconds",
    "Prediction latency",
    buckets=[0.01, 0.025, 0.05, 0.075, 0.1, 0.25, 0.5, 1.0]
)


class PredictRequest(BaseModel):
    features: list[float]
    model_version: Optional[str] = "v1"


class PredictResponse(BaseModel):
    prediction: float
    model_version: str
    latency_ms: float


@app.get("/")
async def root():
    return {
        "name": "Model Server",
        "version": "1.0.0",
        "pod": os.environ.get("HOSTNAME", "local"),
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/ready")
async def ready():
    return {"status": "ready"}


@app.post("/predict", response_model=PredictResponse)
async def predict(request: PredictRequest):
    import time
    start = time.time()
    
    # Demo prediction
    prediction = sum(request.features) / len(request.features) if request.features else 0.5
    
    latency_ms = (time.time() - start) * 1000
    
    PREDICTIONS_TOTAL.inc()
    PREDICTION_LATENCY.observe(latency_ms / 1000)
    
    return PredictResponse(
        prediction=prediction,
        model_version=request.model_version,
        latency_ms=round(latency_ms, 2),
    )


@app.get("/metrics")
async def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
