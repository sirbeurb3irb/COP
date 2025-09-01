COP System (per Spec)

Quick start
- Prereqs: Docker + Docker Compose
- Run: docker compose up -d --build
- Frontend: http://localhost:5173
- Backend: http://localhost:8000/api/v1/health

Services
- Postgres/PostGIS: geospatial store
- Neo4j: knowledge graph
- Redpanda (Kafka-compatible): messaging bus
- MinIO: object storage for orders/print packs
- Backend (FastAPI): REST endpoints per spec §10
- Frontend (React + MapLibre): map workspace per §7

Notes
- Auth is stubbed; add real OAuth2 later
- Endpoints are stubbed; extend with schemas from spec §9

