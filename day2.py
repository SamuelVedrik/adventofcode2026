from collections import Counter

PATTERN = "roygbv"


def get_distance(current, target):
    current_position = PATTERN.index(current)
    target_position = PATTERN.index(target)
    if current_position >= target_position:
        distance = len(PATTERN) - (current_position - target_position)
    else:
        distance = target_position - current_position
    return distance

def part1(inputs):
    current_position = "r"
    current_distance = 0
    for next_target in inputs:
        distance = get_distance(current_position, next_target)
        current_position = next_target
        current_distance += distance
    print(current_distance)
    
def part2(inputs):
    instruction_counts = Counter(list(inputs))
    current = "r"
    total_distance = 0
    used_up = set()
    while len(used_up) < len(instruction_counts):
        new_best_position = None
        new_best_position_num = None
        new_best_distance = -1
        for new_position, number in instruction_counts.items():
            if new_position in used_up:
                continue
            distance = get_distance(current, new_position)
            if new_best_distance < distance:
                new_best_position = new_position
                new_best_distance = distance
                new_best_position_num = number
        total_distance += new_best_distance + (len(PATTERN) * (new_best_position_num-1))
        current = new_best_position
        used_up.add(new_best_position)
        print(new_best_position, total_distance, new_best_distance, new_best_position_num)
    
    print(total_distance)


if __name__ == "__main__":
    with open("./inputs/day2/input.txt") as f:
        inputs = f.read().strip()
    part2(inputs)
    
    