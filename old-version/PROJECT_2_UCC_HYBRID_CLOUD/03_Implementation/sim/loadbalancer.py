"""Compare load-balancing algorithms under skewed request cost."""
import random, itertools
import numpy as np

def simulate(algo, n_servers=6, n_requests=20000, seed=1, weights=None):
    rng = random.Random(seed)
    load = np.zeros(n_servers)
    rr = itertools.cycle(range(n_servers))
    weights = weights or [1] * n_servers
    wrr = itertools.cycle([i for i, w in enumerate(weights) for _ in range(w)])
    for _ in range(n_requests):
        cost = rng.expovariate(1.0)          # heavy-tailed-ish request cost
        if algo == "round_robin": i = next(rr)
        elif algo == "weighted_rr": i = next(wrr)
        elif algo == "least_connections": i = int(load.argmin())
        elif algo == "random": i = rng.randrange(n_servers)
        else: raise ValueError(algo)
        load[i] += cost
    return {"algo": algo, "max_over_mean": round(load.max() / load.mean(), 3),
            "std": round(float(load.std()), 2)}
