import time
import json

dimensions = (50, 50)
with open("benchmarkboard.json") as f:
    universe = json.load(f)

new_universe = [[0 for _ in range(dimensions[1])] for _ in range(dimensions[0])]

n = 1000
directions = ((-1,0),(1,0),(0,1),(0,-1),(-1,1),(1,-1),(-1,-1),(1,1))

start = time.perf_counter()
for _ in range(n):
    for x in range(dimensions[0]):
        row_u = universe[x]      # local reference (faster than repeated indexing)
        row_new = new_universe[x]
        for y in range(dimensions[1]):
            neighbors = 0
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < dimensions[0] and 0 <= ny < dimensions[1]:
                    neighbors += universe[nx][ny]

            if row_u[y]:
                row_new[y] = 1 if neighbors in (2, 3) else 0
            else:
                row_new[y] = 1 if neighbors == 3 else 0

    # swap boards without copying
    universe, new_universe = new_universe, universe

print("Average Time Elapsed:", ((time.perf_counter() - start) * 1000) / n, "milliseconds")
