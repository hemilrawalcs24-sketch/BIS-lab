import random


def sphere(point):
    return sum(x * x for x in point)


def optimize(seed=7):
    rng = random.Random(seed)
    positions = [[rng.uniform(-5, 5) for _ in range(2)] for _ in range(30)]
    velocities = [[0.0, 0.0] for _ in positions]
    personal = [p.copy() for p in positions]
    for _ in range(100):
        leader = min(personal, key=sphere).copy()
        for i, point in enumerate(positions):
            for j, x in enumerate(point):
                attraction = rng.random() * (personal[i][j] - x)
                attraction += rng.random() * (leader[j] - x)
                velocities[i][j] = 0.7 * velocities[i][j] + 1.5 * attraction
                point[j] = max(-5, min(5, x + velocities[i][j]))
            if sphere(point) < sphere(personal[i]):
                personal[i] = point.copy()
    return min(personal, key=sphere)


if __name__ == "__main__":
    point = optimize()
    print("Best point:", point, "Sphere value:", sphere(point))
