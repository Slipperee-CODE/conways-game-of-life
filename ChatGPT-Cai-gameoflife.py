from random import randint
import time
import json

directions = ((-1,0),(1,0),(0,1),(0,-1),(-1,1),(1,-1),(-1,-1),(1,1))

def generate_board(board_size):
    return [[randint(0,1) for _ in range(board_size)] for _ in range(board_size)]

def store_benchmark(life_list):
    with open("benchmarkboard.json", "w") as f:
        json.dump(life_list, f)

def get_benchmark():
    with open("benchmarkboard.json") as f:
        return json.load(f)

def generate_and_store_new_benchmark(board_size):
    store_benchmark(generate_board(board_size))

def update_life_list(life_list: list, board_size: int):
    updated_life_list = []
    for i in range(board_size):
        curr_row = []
        for j in range(board_size):
            alive_neighbors = 0
            for dx, dy in directions:
                x, y = i+dx, j+dy
                if 0 <= x < board_size and 0 <= y < board_size:
                    alive_neighbors += life_list[x][y]

            curr_status = life_list[i][j]
            if curr_status == 1:  # alive
                curr_row.append(1 if alive_neighbors in (2, 3) else 0)
            else:  # dead
                curr_row.append(1 if alive_neighbors == 3 else 0)

        updated_life_list.append(curr_row)
    return updated_life_list


# -------------------
# Benchmark section
# -------------------

board_size = 50
# generate_and_store_new_benchmark(board_size)
life_list = get_benchmark()

iterations = 1000

n = 1
start = time.perf_counter()
while n <= iterations:
    life_list = update_life_list(life_list, board_size)
    n += 1

print("Average Time Elapsed:", ((time.perf_counter() - start) * 1000) / iterations, "milliseconds")
