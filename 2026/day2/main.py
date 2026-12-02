#!/usr/bin/env python3
import time
import re


def read_file(file_name):
    with open(file_name) as input_file:
        return input_file.read().splitlines()[0]


def travel(start_color, to_color):
    colors = "roygbv"
    start_index = colors.index(start_color)
    to_index = colors.index(to_color)
    if to_index > start_index:
        return to_index - start_index
    else:
        return to_index - start_index + len(colors)


def parse_line(line):
    return re.compile(r'\d+').findall(line)


def solve_part1(instructions):
    current_position = 'r'
    travel_distance = 0
    for instruction in instructions:
        travel_distance += travel(current_position, instruction)
        current_position = instruction
    return travel_distance


def solve_part2(raw_instructions):

    # Init Instruction as dictionnary (key=colors, value=colors_count)
    instructions = {}
    for instruction in raw_instructions:
        if instruction in instructions:
            instructions[instruction] += 1
        else:
            instructions[instruction] = 1


    current_position = "r"
    travel_distance = 0

    # While there instructions remaining
    while len(instructions.keys()) > 0:
        # Choose next position as the furthest point
        position_travel = [(key, travel(current_position, key)) for key in instructions.keys()]
        next_point, distance = sorted(position_travel, key=lambda x: x[1], reverse=True)[0]

        # If position is the same as current, process all same colors
        if current_position == next_point:
            travel_distance += distance * instructions[next_point]
            instructions.pop(next_point)
        # Else move to next position and increase distance
        else:
            travel_distance += distance
            instructions[next_point] -= 1

        current_position = next_point
    return travel_distance


if __name__ == '__main__':
    # Parse input file
    data = read_file("inputs/example1.txt")
    data = read_file("inputs/example2.txt")
    data = read_file("inputs/input.txt")

    # Part 1
    start_time = time.time()
    print("Part 1: " + str(solve_part1(data)))
    print("-> Part1 solved in: ", (time.time() - start_time))

    # Part 2
    start_time = time.time()
    print("Part 2: " + str(solve_part2(data)))
    print("-> Part2 solved in: ", (time.time() - start_time))
