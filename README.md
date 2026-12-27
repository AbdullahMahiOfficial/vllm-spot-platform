# vLLM Spot Platform — Cost-Aware LLM Inference Router on Azure AKS

**Live Dashboard:** [vllm.iit-ju.tech](http://vllm.iit-ju.tech) · **Cloud:** Azure AKS (`aks-vllm-rt-dev`) · **IaC:** Terraform · **API:** FastAPI (Python 3.12) · **Observability:** Prometheus · **CI/CD:** GitHub Actions

A production-oriented, **cost-aware AI inference routing and resilience platform** deployed on **Azure Kubernetes Service (AKS)**. It dynamically balances Large Language Model (LLM) traffic between low-cost **Spot GPU pools** and a resilient **CPU fallback queue**, combining real-time failover control, Prometheus observability, and infrastructure-as-code automation.

---

## Executive Summary

| Challenge | Engineering Solution | Business & Operational Impact |
| :--- | :--- | :--- |
| Running LLMs on dedicated On-Demand GPUs drives unsustainable cloud spend | Intelligent routing layer prioritizes **Spot GPU** compute pools | **60–80% reduction** in GPU compute cost |
| Spot instances can be evicted/reclaimed with minimal warning | Automated health tracking triggers instant failover to `cpu-queue` | **Zero downtime** & graceful degradation under preemption |
| Lack of visibility into preemption events & queue pressure | Native **Prometheus** telemetry + auto-refreshing status dashboard | Real-time SLO tracking, capacity planning, & incident response |

---

## Architecture & Control Flow

```text
                       Client / Inference Requests
                                    │
                                    ▼
                 Cloudflare DNS (vllm.iit-ju.tech)
                                    │
                                    ▼
                 Azure LoadBalancer (Public Endpoint)
                                    │
                                    ▼
      ┌───────────────────────────────────────────────────────────┐
      │         Azure Kubernetes Service (aks-vllm-rt-dev)        │
      │                                                           │
      │   ┌───────────────────────────────────────────────────┐   │
      │   │        vLLM Spot Router (FastAPI / Py 3.12)       │   │
      │   │  • Health-aware traffic steering                  │   │
      │   │  • Auto-refreshing HTML/JS dashboard (2s poll)    │   │
      │   │  • Prometheus metrics exporter (/metrics)         │   │
      │   └──────────────┬─────────────────────┬──────────────┘   │
      │                  │                     │                  │
      │         Spot Healthy              Spot Evicted            │
      │                  ▼                     ▼                  │
      │         ┌────────────────┐    ┌────────────────┐          │
      │         │    gpu-spot    │    │   cpu-queue    │          │
      │         │ (Cost-Optimal) │    │  (Zero-Drop)   │          │
      │         └────────────────┘    └────────────────┘          │
      └───────────────────────────────────────────────────────────┘
                                    ▲
               Azure Container Registry (vllmrtacr6791.azurecr.io)
                                    ▲
                  Terraform (azurerm) + GitHub Actions CI/CD