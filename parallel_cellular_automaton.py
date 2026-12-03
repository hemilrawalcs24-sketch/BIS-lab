from concurrent.futures import ProcessPoolExecutor


def next_row(rows):
    above, current, below = rows
    padded = [[0, *row, 0] for row in (above, current, below)]
    result = []
    for i, alive in enumerate(current):
        neighbors = sum(sum(row[i:i + 3]) for row in padded) - alive
        result.append(int(neighbors == 3 or (alive and neighbors == 2)))
    return result


def simulate(grid, generations):
    border = [0] * len(grid[0])
    with ProcessPoolExecutor(max_workers=2) as pool:
        for _ in range(generations):
            rows = [border, *grid, border]
            grid = list(pool.map(next_row, zip(rows, rows[1:], rows[2:])))
    return grid


if __name__ == "__main__":
    grid = [[0] * 7 for _ in range(7)]
    for r, c in [(1, 2), (2, 3), (3, 1), (3, 2), (3, 3)]:
        grid[r][c] = 1
    print("Game of Life after four generations:")
    for row in simulate(grid, 4):
        print(" ".join(str(cell) for cell in row))
