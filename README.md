# vLLM Spot Platform — Cost-Aware LLM Inference Router on Azure AKS

[![Live Demo](https://img.shields.io/badge/Live_Dashboard-vllm.iit--ju.tech-2ea44f?style=flat-square)](http://vllm.iit-ju.tech)
[![Cloud](https://img.shields.io/badge/Cloud-Azure_AKS-0078D4?style=flat-square&logo=microsoftazure)](https://azure.microsoft.com/)
[![IaC](https://img.shields.io/badge/IaC-Terraform-7B42BC?style=flat-square&logo=terraform)](https://www.terraform.io/)

## What is this project?
**vllm-spot-platform** is an end-to-end, cost-aware AI inference routing and simulation platform deployed on **Azure Kubernetes Service (AKS)**. It intelligently routes incoming LLM requests between low-cost **Spot GPU pools** and a reliable **CPU fallback queue**, complete with a live web dashboard and Prometheus metrics.

## Why did I build it? (Real-World Problem & Solution)
- **The Problem:** Running Large Language Models (LLMs) on dedicated cloud GPUs is extremely expensive. Switching to **Spot GPUs** cuts compute costs by 60–80%, but cloud providers can evict (reclaim) Spot instances at any time with little notice—causing downtime and failed user requests.
- **The Solution:** This router continuously tracks Spot GPU health:
  - When **Spot GPU is healthy** → routes traffic to `gpu-spot` (maximum cost savings).
  - When **Spot GPU is evicted / unavailable** → automatically fails over to `cpu-queue` (zero downtime, graceful degradation).

## Architecture & Tech Stack
- **Application & Live UI:** FastAPI (Python 3.12) + Auto-refreshing HTML/JS Dashboard + Prometheus `/metrics`
- **Containerization:** Docker + Azure Container Registry (`vllmrtacr6791.azurecr.io`)
- **Orchestration:** Azure Kubernetes Service (`aks-vllm-rt-dev`) with Public LoadBalancer
- **Infrastructure as Code (IaC):** Terraform (`azurerm`)
- **CI/CD:** GitHub Actions
- **DNS & Edge:** Cloudflare DNS (`vllm.iit-ju.tech`)

## Repository Modules
| Module | Purpose |
| :--- | :--- |
| `vllm-spot-router/` | Core FastAPI router, Live Dashboard UI, Prometheus metrics, Kubernetes manifests, and Terraform IaC |
| `spot-drain-sim/` | Spot preemption and pod drain simulator |
| `llm-queue-backpressure-sim/` | CPU fallback queue backpressure and retry-budget simulator |
| `llm-token-cost-estimator/` | CLI estimator comparing On-Demand vs. blended Spot GPU and CPU costs |
| `llm-latency-sla-checker/` | TTFT, p95 latency, and error-rate SLO evaluator |
| `vllm-autoscale-policy-sim/` | Autoscaling decision simulator for Spot GPU and CPU pools |

## Live API Endpoints
- **`GET /`** — Live Web Status Dashboard (auto-refreshes every 2s)
- **`GET /health`** — Health check & currently active pool (`gpu-spot` or `cpu-queue`)
- **`GET /metrics`** — Prometheus metrics (`vllm_spot_healthy`, `vllm_router_requests_total`, `vllm_spot_requests_total`, `vllm_fallback_requests_total`, `vllm_spot_evictions_total`)
- **`POST /v1/route`** — Routes an inference request to the active pool
- **`POST /admin/spot/up`** — Simulates Spot GPU recovery (marks pool healthy)
- **`POST /admin/spot/evict`** — Simulates a Spot GPU eviction event

## Quick Simulation Test
```bash
python vllm-autoscale-policy-sim/sim/autoscale_sim.py --queue-depth 18 --gpu-util 85.0