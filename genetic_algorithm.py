import random


def fitness(bits):
    x = int(bits, 2)
    return -(x - 173) ** 2


def optimize(seed=7):
    rng = random.Random(seed)
    population = [format(rng.randrange(256), "08b") for _ in range(40)]
    for _ in range(80):
        best = max(population, key=fitness)
        offspring = [best]
        while len(offspring) < len(population):
            parents = [max(rng.sample(population, 3), key=fitness) for _ in range(2)]
            cut = rng.randrange(1, 8)
            child = parents[0][:cut] + parents[1][cut:]
            offspring.append("".join(str(1 - int(b)) if rng.random() < 0.04 else b for b in child))
        population = offspring
    return int(max(population, key=fitness), 2)


if __name__ == "__main__":
    print("Best x for maximizing -(x - 173)^2:", optimize())
