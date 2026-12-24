# ESOF401 Notes API - From Code to Production

- **Student Name:** Osamah Albashiri
- **Student ID:** 20222022778

A small Python FastAPI notes service packaged with Docker, automated with GitHub Actions, and observed using Prometheus, Grafana, and Loki.

## Endpoints
- `GET /health` - Returns application health status and student info.
- `GET /notes` - Lists stored notes.
- `POST /notes/{note_id}?text=...` - Adds a new note.
- `GET /simulate-error` - Intentionally returns HTTP 500 and logs an error.
- `GET /metrics` - Exposes Prometheus metrics.

## How to Run Locally
Make sure Docker Desktop is running, then run:
```bash
docker compose up --build -d