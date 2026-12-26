import argparse
import json

def evaluate_sla(ttft_ms: float, p95_ms: float, error_rate_pct: float, max_ttft_ms: float, max_p95_ms: float, max_error_pct: float) -> dict:
    breaches = []
    if ttft_ms > max_ttft_ms:
        breaches.append('ttft_exceeded')
    if p95_ms > max_p95_ms:
        breaches.append('p95_exceeded')
    if error_rate_pct > max_error_pct:
        breaches.append('error_rate_exceeded')
    return {
        'status': 'pass' if not breaches else 'breach',
        'recommended_pool': 'gpu-spot' if not breaches else 'cpu-queue',
        'breaches': breaches,
        'metrics': {
            'ttft_ms': ttft_ms,
            'p95_ms': p95_ms,
            'error_rate_pct': error_rate_pct,
        },
    }

def main() -> None:
    parser = argparse.ArgumentParser(description='Evaluate LLM inference latency and error-rate SLA')
    parser.add_argument('--ttft-ms', type=float, default=420.0)
    parser.add_argument('--p95-ms', type=float, default=1850.0)
    parser.add_argument('--error-rate', type=float, default=0.4)
    parser.add_argument('--max-ttft-ms', type=float, default=600.0)
    parser.add_argument('--max-p95-ms', type=float, default=2200.0)
    parser.add_argument('--max-error-rate', type=float, default=1.0)
    args = parser.parse_args()
    result = evaluate_sla(args.ttft_ms, args.p95_ms, args.error_rate, args.max_ttft_ms, args.max_p95_ms, args.max_error_rate)
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
