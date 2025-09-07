import time
import random
import os
import json

def get_benchmark():
    with open("benchmarkboard.json",) as f:
        return json.load(f)

dimensions = (50, 50) # (int(input("How tall is the universe? ")), int(input("How long is the universe? ")))
# universe = [[True if bool(random.getrandbits(1)) else False for _ in range(dimensions[1])] for _ in range(dimensions[0])]
universe = get_benchmark()
new_universe = [[0 for _ in range(dimensions[1])] for _ in range(dimensions[0])]

cmap = {0: "⋅", 1: "■"}
t = []
n = 1000
directions = ((-1,0),(1,0),(0,1),(0,-1),(-1,1),(1,-1),(-1,-1),(1,1))


def countAdjacent(x, y):
    neighbors = 0
    for direction in directions:
        if 0 <= x+direction[0] < dimensions[0] and 0 <= y+direction[1] < dimensions[1]:
            neighbors += universe[x+direction[0]][y+direction[1]]
    return neighbors

start = time.perf_counter()
i = 0
while i < n:
    # Clear screen
    # os.system("cls" if os.name == "nt" else "clear")

    # Print universe
    # print("\n".join(" ".join(cmap[cell] for cell in row) for row in universe))

    # Start timing
    # start = time.perf_counter()

    # Update function
    for x in range(dimensions[0]):
        for y in range(dimensions[1]):
            adjacent = countAdjacent(x, y)
            if universe[x][y]:
                new_universe[x][y] = 1 if adjacent in (2, 3) else 0
            else:
                new_universe[x][y] = 1 if adjacent == 3 else 0
    new_universe, universe = universe, new_universe

    i +=1
    
    # End timing
    # end = time.perf_counter()

    # Add duration to list
    # t.append((end - start) * 1000)

    # Print time
    # print(f"{t[-1]:.4f} ms")

    # Wait a bit
    # time.sleep(1)

# print(f"Average time between life updates: {sum(t) / len(t):.4f} ms")
print("Average Time Elapsed:",((time.perf_counter()-start)*1000)/n,"milliseconds")