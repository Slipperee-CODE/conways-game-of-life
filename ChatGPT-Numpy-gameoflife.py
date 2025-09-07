import numpy as np
import time
import json
from scipy.signal import convolve2d

# Load benchmark board (convert to NumPy array)
start = time.perf_counter()
with open("benchmarkboard.json") as f:
    universe = np.array(json.load(f), dtype=np.uint8)

n = 1000  # iterations

# Define convolution kernel for 8 neighbors
kernel = np.array([[1,1,1],
                   [1,0,1],
                   [1,1,1]], dtype=np.uint8)
print(time.perf_counter()-start)

start = time.perf_counter()
for _ in range(n):
    # Count neighbors using convolution
    neighbors = convolve2d(universe, kernel, mode="same", boundary="fill", fillvalue=0)

    # Apply Conway's rules vectorized
    universe = np.where((universe == 1) & ((neighbors == 2) | (neighbors == 3)), 1,
               np.where((universe == 0) & (neighbors == 3), 1, 0)).astype(np.uint8)

print("Average Time Elapsed:", ((time.perf_counter() - start) * 1000) / n, "milliseconds")
