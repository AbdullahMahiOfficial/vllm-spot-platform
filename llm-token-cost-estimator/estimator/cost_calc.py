import argparse
import json

def estimate_cost(tokens_millions: float, on_demand_rate: float, spot_rate: float, cpu_rate: float, spot_ratio: float) -> dict:
    cpu_ratio = round(1.0 - spot_ratio, 4)
    on_demand_cost = round(tokens_millions * on_demand_rate, 4)
    blended_cost = round(tokens_millions * ((spot_ratio * spot_rate) + (cpu_ratio * cpu_rate)), 4)
    savings = round(on_demand_cost - blended_cost, 4)
    savings_pct = round((savings / on_demand_cost) * 100, 2) if on_demand_cost > 0 else 0.0
    return {
        'tokens_millions': tokens_millions,
        'spot_ratio': spot_ratio,
        'cpu_fallback_ratio': cpu_ratio,
        'on_demand_cost_usd': on_demand_cost,
        'blended_cost_usd': blended_cost,
        'savings_usd': savings,
        'savings_pct': savings_pct,
    }

def main() -> None:
    parser = argparse.ArgumentParser(description='Estimate LLM inference cost across Spot GPU and CPU fallback')
    parser.add_argument('--tokens-m', type=float, default=10.0)
    parser.add_argument('--on-demand-rate', type=float, default=1.20)
    parser.add_argument('--spot-rate', type=float, default=0.45)
    parser.add_argument('--cpu-rate', type=float, default=0.80)
    parser.add_argument('--spot-ratio', type=float, default=0.85)
    args = parser.parse_args()
    result = estimate_cost(args.tokens_m, args.on_demand_rate, args.spot_rate, args.cpu_rate, args.spot_ratio)
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
