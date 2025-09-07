from random import randint
import time
import json

directions = ((-1,0),(1,0),(0,1),(0,-1),(-1,1),(1,-1),(-1,-1),(1,1))
ALIVE_CHAR = "0"
DEAD_CHAR = "."

def generate_board(board_size):
    return [[randint(0,1) for i in range(board_size)] for j in range(board_size)]

def store_benchmark(life_list):
    with open("benchmarkboard.json", "w") as f:
        json.dump(life_list, f)

def get_benchmark():
    with open("benchmarkboard.json",) as f:
        return json.load(f)
    
def generate_and_store_new_benchmark(board_size):
    store_benchmark(generate_board(board_size))

def update_life_list(life_list: list):
    updated_life_list = []
    for i in range(board_size):
        curr_row = []
        for j in range(board_size):
            alive_neighbors = 0
            for direction in directions:
                x, y = i+direction[0], j+direction[1]
                if x < 0 or x > board_size-1 or y < 0 or y > board_size-1:
                    continue
                alive_neighbors += life_list[x][y]

            curr_status = life_list[i][j]
            if alive_neighbors > 3 or alive_neighbors < 2 or (1-curr_status and alive_neighbors != 3):
                curr_row.append(0)
            else:
                curr_row.append(1)

        updated_life_list.append(curr_row)
    return updated_life_list


board_size = 50
#life_list = generate_board(board_size)

#generate_and_store_new_benchmark(board_size)
life_list = get_benchmark()

iterations = 1000

n = 1
start = time.perf_counter()
while n <= iterations:
    life_list = update_life_list(life_list)
    n += 1
    #print(formatted_life_string)

print("Average Time Elapsed:",((time.perf_counter()-start)*1000)/iterations,"milliseconds")