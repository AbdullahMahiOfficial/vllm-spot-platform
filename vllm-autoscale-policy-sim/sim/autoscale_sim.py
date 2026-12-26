import argparse
import json

def decide_scaling(queue_depth: int, gpu_util_pct: float, current_replicas: int, min_replicas: int, max_replicas: int) -> dict:
    action = 'hold'
    target_replicas = current_replicas
    reason = 'within_thresholds'

    if queue_depth >= 15 or gpu_util_pct >= 80.0:
        if current_replicas < max_replicas:
            action = 'scale_up'
            target_replicas = min(max_replicas, current_replicas + 1)
            reason = 'high_pressure'
    elif queue_depth <= 2 and gpu_util_pct <= 30.0:
        if current_replicas > min_replicas:
            action = 'scale_down'
            target_replicas = max(min_replicas, current_replicas - 1)
            reason = 'low_utilization'

    return {
        'action': action,
        'current_replicas': current_replicas,
        'target_replicas': target_replicas,
        'reason': reason,
        'metrics': {
            'queue_depth': queue_depth,
            'gpu_util_pct': gpu_util_pct,
        },
    }

def main() -> None:
    parser = argparse.ArgumentParser(description='Simulate vLLM Spot/CPU autoscaling policy decisions')
    parser.add_argument('--queue-depth', type=int, default=18)
    parser.add_argument('--gpu-util', type=float, default=85.0)
    parser.add_argument('--current-replicas', type=int, default=2)
    parser.add_argument('--min-replicas', type=int, default=1)
    parser.add_argument('--max-replicas', type=int, default=6)
    args = parser.parse_args()
    result = decide_scaling(args.queue_depth, args.gpu_util, args.current_replicas, args.min_replicas, args.max_replicas)
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
