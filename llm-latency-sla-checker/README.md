# llm-latency-sla-checker

CLI check for LLM inference TTFT, p95 latency, and error-rate SLO compliance with GPU Spot to CPU queue recommendations.

## Usage

```bash
python checker/sla_check.py --ttft-ms 420 --p95-ms 1850 --error-rate 0.4
```
