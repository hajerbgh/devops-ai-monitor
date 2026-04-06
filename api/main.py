from fastapi import FastAPI
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import random
import time

app = FastAPI(title="AI Model Monitor")

# ── Métriques Prometheus ──────────────────────────────────────
REQUEST_COUNT = Counter(
    "model_requests_total",
    "Nombre total de requêtes",
    ["endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "model_request_latency_seconds",
    "Latence des requêtes en secondes",
    buckets=[0.1, 0.25, 0.5, 1.0, 2.5, 5.0]
)

PREDICTION_CONFIDENCE = Histogram(
    "model_prediction_confidence",
    "Score de confiance du modèle",
    buckets=[0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 1.0]
)

# ── Faux modèle de détection ──────────────────────────────────
def fake_model_predict(image_url: str):
    # Simule un vrai modèle avec latence variable
    time.sleep(random.uniform(0.05, 0.8))

    # Simule des erreurs aléatoires (5% du temps)
    if random.random() < 0.05:
        raise ValueError("Model inference failed")

    labels = ["fake", "real", "deepfake", "manipulated"]
    confidence = random.uniform(0.6, 0.99)

    return {
        "label": random.choice(labels),
        "confidence": round(confidence, 3)
    }

# ── Endpoints ─────────────────────────────────────────────────
@app.get("/")
def root():
    return {"status": "ok", "service": "AI Monitor"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(image_url: str):
    start = time.time()
    try:
        result = fake_model_predict(image_url)
        duration = time.time() - start

        # Enregistre les métriques
        REQUEST_COUNT.labels(endpoint="/predict", status="success").inc()
        REQUEST_LATENCY.observe(duration)
        PREDICTION_CONFIDENCE.observe(result["confidence"])

        return {
            "status": "success",
            "prediction": result,
            "latency_ms": round(duration * 1000, 2)
        }

    except Exception as e:
        REQUEST_COUNT.labels(endpoint="/predict", status="error").inc()
        return {"status": "error", "message": str(e)}

@app.get("/metrics")
def metrics():
    # Endpoint que Prometheus va scraper toutes les 15s
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)