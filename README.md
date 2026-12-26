# vllm-spot-platform

End-to-end monorepo for cost-aware LLM inference on Azure Kubernetes Service (AKS) with Spot GPU scheduling, CPU fallback queues, SLA checking, and autoscaling simulation.

## Modules

- llm-spot-router/: FastAPI router, Prometheus metrics, Kubernetes manifests, and Terraform starter config
- spot-drain-sim/: Spot preemption and pod drain simulator
- llm-queue-backpressure-sim/: CPU fallback queue backpressure and retry-budget simulator
- llm-token-cost-estimator/: CLI estimator comparing On-Demand vs blended Spot GPU and CPU costs
- llm-latency-sla-checker/: TTFT, p95 latency, and error-rate SLO evaluator
- llm-autoscale-policy-sim/: Autoscaling decision simulator for Spot GPU and CPU pools

## Quick Test

```bash
python vllm-autoscale-policy-sim/sim/autoscale_sim.py --queue-depth 18 --gpu-util 85.0
```
