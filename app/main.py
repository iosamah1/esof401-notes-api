import json
import logging
import os
import time
from fastapi import FastAPI, HTTPException, Request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response

STUDENT_INFO = os.getenv("STUDENT_INFO", "Osamah_Albashiri_20222022778")

# 1. Structured JSON Logger
class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "service": "esof401-notes-api",
            "student": STUDENT_INFO,
            "message": record.getMessage(),
        }
        return json.dumps(log_record)

handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("app")
logger.setLevel(logging.INFO)
logger.addHandler(handler)

app = FastAPI(title=f"ESOF401 Notes API - {STUDENT_INFO}")

# 2. Prometheus Metrics
REQUEST_COUNT = Counter(
    "http_requests_total", "Total HTTP requests", ["method", "endpoint", "status"]
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds", "HTTP request latency", ["endpoint"]
)

notes_db = {1: "Complete ESOF401 project deployment and monitoring"}

@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time

    if request.url.path != "/metrics":
        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=request.url.path,
            status=response.status_code,
        ).inc()
        REQUEST_LATENCY.labels(endpoint=request.url.path).observe(duration)
    return response

@app.get("/health")
def health_check():
    logger.info("Health check endpoint called")
    return {"status": "healthy", "owner": STUDENT_INFO}

@app.get("/notes")
def get_notes():
    logger.info(f"Retrieved {len(notes_db)} notes")
    return {"notes": notes_db}

@app.post("/notes/{note_id}")
def create_note(note_id: int, text: str):
    if note_id in notes_db:
        logger.warning(f"Attempted to overwrite existing note ID {note_id}")
        raise HTTPException(status_code=400, detail="Note ID already exists")
    notes_db[note_id] = text
    logger.info(f"Created note ID {note_id}")
    return {"id": note_id, "text": text}

@app.get("/simulate-error")
def simulate_error():
    logger.error("Simulated critical failure triggered for observability demo")
    raise HTTPException(status_code=500, detail="Simulated Internal Server Error")

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
    