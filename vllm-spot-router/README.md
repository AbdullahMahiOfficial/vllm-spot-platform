# vllm-spot-router

Lightweight FastAPI routing service for `vllm` inference workloads with GPU Spot failover to a CPU queue, Prometheus metrics, and Kubernetes manifests.

## Endpoints

- `GET /health`: Router health, Spot status, and active pool.
- `POST /v1/route?model=default`: Routes requests to `gpu-spot` or `cpu-queue`.
- `POST /admin/spot/up`: Marks `gpu-spot` healthy and switches active pool.
- `POST /admin/spot/evict`: Simulates Spot eviction, increments eviction counter, and falls back to `cpu-queue`.
- `GET /metrics`: Prometheus text exposition metrics (`vllm_spot_healthy`, `vllm_router_requests_total`, `vllm_spot_requests_total`, `vllm_fallback_requests_total`, `vllm_spot_evictions_total`).

## Local Development

```bash
uvicorn app:app --reload --app-dir router --port 8080
```

## Kubernetes

```bash
kubectl apply -f k8s/router-deploy.yaml
```
