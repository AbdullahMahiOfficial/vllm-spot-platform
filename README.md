# vLLM Spot Platform — Cost-Aware LLM Inference Router on Azure AKS

[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-vllm.iit--ju.tech-10b981?style=flat-square&logo=cloudflare&logoColor=white)](http://vllm.iit-ju.tech)
[![Azure AKS](https://img.shields.io/badge/Azure-AKS-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)](https://azure.microsoft.com/en-us/products/kubernetes-service)
[![Terraform](https://img.shields.io/badge/IaC-Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white)](https://www.terraform.io/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI_(Python_3.12)-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Prometheus](https://img.shields.io/badge/Observability-Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white)](https://prometheus.io/)
[![GitHub Actions](https://img.shields.io/badge/CI%2FCD-GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)](https://github.com/features/actions)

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

  ## Quick Simulation Test
```bash
python vllm-autoscale-policy-sim/sim/autoscale_sim.py --queue-depth 18 --gpu-util 85.0