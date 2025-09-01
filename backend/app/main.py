from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="COP Backend", version="0.1.0", root_path="")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class HealthResponse(BaseModel):
    status: str


@app.get("/api/v1/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


# Placeholders for required endpoints
@app.get("/api/v1/map/layers")
def get_map_layers(types: str = "nodes,routes,units,cyber"):
    return {"types": types.split(","), "layers": []}


@app.get("/api/v1/sustainment/commodities")
def get_commodities(window: str = "T+48"):
    return {"window": window, "nodes": []}


@app.post("/api/v1/sustainment/commodity")
def upsert_commodity(payload: dict):
    return {"ok": True, "id": payload.get("id")}


@app.post("/api/v1/movement/convoy")
def create_convoy(payload: dict):
    return {"ok": True, "convoy_id": payload.get("convoy_id")}


@app.patch("/api/v1/movement/convoy/{convoy_id}")
def update_convoy(convoy_id: str, payload: dict):
    return {"ok": True, "convoy_id": convoy_id}


@app.post("/api/v1/cyber/event")
def create_cyber_event(payload: dict):
    return {"ok": True, "event_id": payload.get("event_id")}


@app.get("/api/v1/cyber/events")
def list_cyber_events(since: str | None = None):
    return {"since": since, "events": []}


@app.post("/api/v1/sensemaking/assumption")
def upsert_assumption(payload: dict):
    return {"ok": True}


@app.get("/api/v1/sensemaking/deviations")
def get_deviations():
    return {"deviations": []}


@app.post("/api/v1/orders/fragord")
def create_fragord():
    return {"ok": True}


@app.get("/api/v1/orders/{order_id}")
def get_order(order_id: str):
    return {"order_id": order_id}


@app.post("/api/v1/decisions/log")
def log_decision(payload: dict):
    return {"ok": True, "decision_id": payload.get("decision_id")}


@app.get("/api/v1/decisions")
def list_decisions(entity: str | None = None):
    return {"entity": entity, "decisions": []}


@app.get("/api/v1/printpacks/{date}")
def get_printpack(date: str):
    return {"date": date, "status": "pending"}

