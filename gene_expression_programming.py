import operator
import random


OPERATORS = {"+": operator.add, "-": operator.sub, "*": operator.mul}
HEAD = 6
TERMINALS = "x12"


def decode(gene):
    children = {}
    cursor = 1
    for i, symbol in enumerate(gene):
        if i == cursor:
            break
        if symbol in OPERATORS:
            children[i] = (cursor, cursor + 1)
            cursor += 2

    def expression(i):
        symbol = gene[i]
        if symbol in OPERATORS:
            left, right = children[i]
            return (symbol, expression(left), expression(right))
        return symbol

    return expression(0)


def evaluate(tree, x):
    if isinstance(tree, tuple):
        op, left, right = tree
        return OPERATORS[op](evaluate(left, x), evaluate(right, x))
    return x if tree == "x" else int(tree)


def error(gene):
    tree = decode(gene)
    return sum((evaluate(tree, x) - (x * x + x + 1)) ** 2 for x in range(-3, 4))


def evolve(seed=7):
    rng = random.Random(seed)
    alphabets = ["+-*" + TERMINALS] * HEAD + [TERMINALS] * (HEAD + 1)
    population = ["".join(rng.choice(chars) for chars in alphabets) for _ in range(100)]
    for _ in range(150):
        scores = {gene: error(gene) for gene in set(population)}
        best = min(population, key=scores.get)
        if scores[best] == 0:
            return best
        offspring = [best]
        while len(offspring) < len(population):
            a, b = [min(rng.sample(population, 4), key=scores.get) for _ in range(2)]
            cut = rng.randrange(1, len(a))
            child = a[:cut] + b[cut:]
            offspring.append("".join(rng.choice(chars) if rng.random() < 0.08 else symbol
                                     for symbol, chars in zip(child, alphabets)))
        population = offspring
    return min(population, key=error)


if __name__ == "__main__":
    gene = evolve()
    print("Expression tree:", decode(gene), "Squared error:", error(gene))
