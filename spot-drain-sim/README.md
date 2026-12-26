# spot-drain-sim

Simulator for Kubernetes Spot preemption notices, pod cordon/drain phases, and CPU queue fallback.

## Usage

```bash
python sim/drain_sim.py --router-url http://localhost:8080 --replicas 2 --grace-seconds 10
```
