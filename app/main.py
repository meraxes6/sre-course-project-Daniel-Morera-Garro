import os
import random
import time
from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="Metrics App")

REQUESTS = Counter("app_requests_total", "Total HTTP requests", ["handler", "code"])
LATENCY = Histogram(
    "app_request_duration_seconds",
    "Request latency",
    buckets=(0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 2.0, 3.0)
)
INPROGRESS = Gauge("app_inprogress_requests", "In-progress requests")


@app.get("/")
def root():
    start = time.time()
    try:
        work_ms = random.randint(20, 800)
        time.sleep(work_ms / 1000.0)
        if random.random() < 0.07:
            REQUESTS.labels("/", "500").inc()
            raise RuntimeError("simulated failure")
        REQUESTS.labels("/", "200").inc()
        return {"ok": True, "work_ms": work_ms}
    finally:
        LATENCY.observe(time.time() - start)


@app.get("/work")
def work():
    start = time.time()
    INPROGRESS.inc()
    try:
        work_ms = random.randint(50, 1200)
        time.sleep(work_ms / 1000.0)
        REQUESTS.labels("/work", "200").inc()
        return {"work_ms": work_ms}
    finally:
        INPROGRESS.dec()
        LATENCY.observe(time.time() - start)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

