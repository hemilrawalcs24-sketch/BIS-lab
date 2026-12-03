import math
import random


def shortest_tour(cities, seed=7):
    rng = random.Random(seed)
    n = len(cities)
    distances = [[math.dist(a, b) for b in cities] for a in cities]
    pheromone = [[1.0] * n for _ in cities]
    best_length = math.inf
    best_route = []
    for _ in range(60):
        tours = []
        for _ in range(20):
            route = [rng.randrange(n)]
            remaining = [i for i in range(n) if i != route[0]]
            while remaining:
                last = route[-1]
                weights = [pheromone[last][j] / max(distances[last][j], 1e-12) ** 2 for j in remaining]
                city = rng.choices(remaining, weights)[0]
                route.append(city)
                remaining.remove(city)
            route.append(route[0])
            length = sum(distances[a][b] for a, b in zip(route, route[1:]))
            tours.append((route, length))
            if length < best_length:
                best_route, best_length = route, length
        pheromone = [[0.8 * amount for amount in row] for row in pheromone]
        for route, length in tours:
            for a, b in zip(route, route[1:]):
                pheromone[a][b] += 1 / max(length, 1e-12)
                pheromone[b][a] = pheromone[a][b]
    return best_route, best_length


if __name__ == "__main__":
    cities = [(0, 0), (1, 4), (3, 5), (5, 3), (4, 0), (2, 2)]
    route, length = shortest_tour(cities)
    print("Tour:", route, "Distance:", round(length, 4))
