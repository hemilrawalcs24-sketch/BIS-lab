import math
import random


def objective(x):
    return (x - 2) ** 2


def optimize(seed=7):
    rng = random.Random(seed)
    nests = [rng.uniform(-10, 10) for _ in range(30)]
    beta = 1.5
    numerator = math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
    denominator = math.gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2)
    scale = (numerator / denominator) ** (1 / beta)
    for _ in range(120):
        for _ in range(len(nests)):
            flight = rng.gauss(0, scale) / max(abs(rng.gauss(0, 1)), 1e-12) ** (1 / beta)
            candidate = max(-10, min(10, rng.choice(nests) + 0.2 * flight))
            target = rng.randrange(len(nests))
            if objective(candidate) < objective(nests[target]):
                nests[target] = candidate
        nests.sort(key=objective)
        nests[-7:] = [rng.uniform(-10, 10) for _ in range(7)]
    return min(nests, key=objective)


if __name__ == "__main__":
    point = optimize()
    print("Best x:", point, "Objective:", objective(point))
