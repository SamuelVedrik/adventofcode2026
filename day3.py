from scipy.signal import correlate
import numpy as np
from tqdm import tqdm

def parse_inputs(inputs: list[str]):
    parsed = []
    for line in inputs:
        line = line.replace("#", "1")
        line = line.replace(".", "0")
        parsed.append([int(c) for c in line])
    return np.array(parsed)

def generate_square_kernel(size):
    kernel = np.zeros((size, size))
    # Set all corners to 1
    kernel[0, 0] = 1
    kernel[0, -1] = 1
    kernel[-1, 0] = 1
    kernel[-1, -1] = 1
    return kernel

def generate_rotated_square_kernels(size):
    kernels = []
    for i in range(size-1):
        kernel = np.zeros((size, size))
        corners = np.array([[0, 0+i], [i, size-1], [size-1-i, 0], [size-1, size-1-i]])
        kernel[corners[:, 0], corners[:, 1]] = 1
        kernels.append(kernel)
    return kernels
        

def part1(inputs: np.ndarray):

    total_squares = 0
    for square_size in range(2, max(inputs.shape)+1):
        kernel = generate_square_kernel(square_size)
        num_square_corners_per_loc = correlate(inputs, kernel, mode='valid', method='fft')
        # When num_square_corners_per_loc == 4, then there is a square
        # using isclose instead because fft introduces some floating point errors
        total_squares += np.isclose(num_square_corners_per_loc, 4).sum()
    
    print("part 1: ", total_squares)

def part2(inputs: np.ndarray):
    total_squares = 0
    
    with tqdm() as bar: 
        for square_size in range(2, max(inputs.shape)+1):
            for kernel in generate_rotated_square_kernels(square_size):
                num_square_corners_per_loc = correlate(inputs, kernel, mode='valid', method='fft')
                # When num_square_corners_per_loc == 4, then there is a square
                # using isclose instead because fft introduces some floating point errors
                total_squares += np.isclose(num_square_corners_per_loc, 4).sum()
                bar.update()
    print("part 2: ", total_squares)


if __name__ == "__main__":
    with open("./inputs/day3/input.txt") as f:
        inputs = f.read().split("\n")
        inputs = parse_inputs(inputs)
    part1(inputs)
    part2(inputs)