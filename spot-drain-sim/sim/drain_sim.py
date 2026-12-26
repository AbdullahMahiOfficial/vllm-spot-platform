import argparse
import json
import time

def run_simulation(router_url: str, replicas: int, grace_seconds: int) -> dict:
    events = []
    events.append({'phase': 'spot_preemption_notice', 'router': router_url, 'ts': int(time.time())})
    for i in range(replicas):
        events.append({'phase': 'cordon_and_drain', 'pod': f'vllm-spot-{i}', 'grace_seconds': grace_seconds})
    events.append({'phase': 'fallback_active', 'target_pool': 'cpu-queue', 'status': 'ready'})
    return {'summary': 'drain_complete', 'events': events}

def main() -> None:
    parser = argparse.ArgumentParser(description='Simulate Kubernetes Spot drain and fallback')
    parser.add_argument('--router-url', default='http://vllm-spot-router:8080')
    parser.add_argument('--replicas', type=int, default=2)
    parser.add_argument('--grace-seconds', type=int, default=15)
    args = parser.parse_args()
    result = run_simulation(args.router_url, args.replicas, args.grace_seconds)
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
