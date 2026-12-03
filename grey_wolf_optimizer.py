import random


def objective(point):
    return sum((x - 1) ** 2 for x in point)


def optimize(seed=7):
    rng = random.Random(seed)
    wolves = [[rng.uniform(-5, 5) for _ in range(2)] for _ in range(30)]
    best = min(wolves, key=objective)
    for iteration in range(100):
        leaders = sorted(wolves, key=objective)[:3]
        scale = 2 * (1 - iteration / 99)
        pack = []
        for wolf in wolves:
            point = []
            for j, x in enumerate(wolf):
                estimates = []
                for leader in leaders:
                    a = rng.uniform(-scale, scale)
                    distance = abs(2 * rng.random() * leader[j] - x)
                    estimates.append(leader[j] - a * distance)
                point.append(max(-5, min(5, sum(estimates) / 3)))
            pack.append(point)
        wolves = pack
        best = min([best, *wolves], key=objective)
    return best


if __name__ == "__main__":
    point = optimize()
    print("Best point:", point, "Objective:", objective(point))
