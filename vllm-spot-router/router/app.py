import os
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
import yaml

CONFIG_PATH = os.getenv("ROUTER_CONFIG", "config.yaml")

app = FastAPI(title="vllm-spot-router")

state = {
    "spot_healthy": False,
    "active_pool": "cpu-queue",
    "route_requests_total": 0,
    "spot_requests_total": 0,
    "fallback_requests_total": 0,
    "spot_evictions_total": 0,
}


def load_config() -> dict:
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    return {}


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "spot_healthy": state["spot_healthy"],
        "active_pool": state["active_pool"],
    }


@app.post("/admin/spot/up")
def spot_up() -> dict:
    state["spot_healthy"] = True
    state["active_pool"] = "gpu-spot"
    return {
        "spot_healthy": state["spot_healthy"],
        "active_pool": state["active_pool"],
    }


@app.post("/admin/spot/evict")
def spot_evict() -> dict:
    if state["spot_healthy"]:
        state["spot_evictions_total"] += 1
    state["spot_healthy"] = False
    state["active_pool"] = "cpu-queue"
    return {
        "spot_healthy": state["spot_healthy"],
        "active_pool": state["active_pool"],
    }


@app.post("/v1/route")
def route(model: str = "default") -> dict:
    state["route_requests_total"] += 1
    if state["spot_healthy"]:
        state["spot_requests_total"] += 1
        return {
            "target_pool": "gpu-spot",
            "reason": "spot-ready",
            "model": model,
        }
    state["fallback_requests_total"] += 1
    return {
        "target_pool": "cpu-queue",
        "reason": "spot-evicted-or-no-quota",
        "model": model,
    }


@app.get("/metrics", response_class=PlainTextResponse)
def metrics() -> str:
    spot_val = 1 if state["spot_healthy"] else 0
    lines = [
        "# HELP vllm_spot_healthy Whether the GPU Spot pool is healthy (1) or evicted (0).",
        "# TYPE vllm_spot_healthy gauge",
        f"vllm_spot_healthy {spot_val}",
        "# HELP vllm_router_requests_total Total routing requests received.",
        "# TYPE vllm_router_requests_total counter",
        f'vllm_router_requests_total {state["route_requests_total"]}',
        "# HELP vllm_spot_requests_total Total requests routed to gpu-spot.",
        "# TYPE vllm_spot_requests_total counter",
        f'vllm_spot_requests_total {state["spot_requests_total"]}',
        "# HELP vllm_fallback_requests_total Total requests routed to cpu-queue fallback.",
        "# TYPE vllm_fallback_requests_total counter",
        f'vllm_fallback_requests_total {state["fallback_requests_total"]}',
        "# HELP vllm_spot_evictions_total Total Spot eviction events recorded.",
        "# TYPE vllm_spot_evictions_total counter",
        f'vllm_spot_evictions_total {state["spot_evictions_total"]}',
    ]
    return "\n".join(lines) + "\n"

from fastapi.responses import FileResponse

@app.get('/', include_in_schema=False)
def dashboard():
    return FileResponse('dashboard.html')
