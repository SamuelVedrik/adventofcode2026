import pandas as pd
import numpy as np


def part1(lines):
    arr = pd.Series(lines)
    sorted_ = arr.value_counts().sort_values(ascending=False)
    print(sorted_.iloc[:3].index)
    print(np.prod(sorted_.iloc[:3].index)) 

def part2(lines):
    arr = pd.Series(lines)
    sorted_ = arr.value_counts().sort_values(ascending=True)
    print(sorted_.iloc[:3].index)
    print(np.prod(sorted_.iloc[:3].index)) 


if __name__ == "__main__":

    with open("./inputs/day1/input.txt") as f:
        lines = f.readlines()
        lines = [int(index) for index in lines]

    part1(lines)
    part2(lines)



