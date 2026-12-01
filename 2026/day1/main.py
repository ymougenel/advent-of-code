#!/usr/bin/env python3
import time
import re

def read_file(file_name):
    with open(file_name) as input_file:
        return [int(line) for line in input_file.read().splitlines()]

def parse_line(line):
    return re.compile(r'\d+').findall(line)

def solve_part1(data):
    occurences = {}
    for d in data:
        if d in occurences:
            occurences[d] += 1
        else:
            occurences[d] = 1
    # Convert dict into list
    occurences = [(k,v) for k,v in occurences.items()]
    # Sort from value count
    occurences= sorted(occurences, key=lambda x: x[1],reverse=True)

    return occurences[0][0] * occurences[1][0] * occurences[2][0]

def solve_part2(data):
    return data

if __name__ == '__main__':

    # Parse input file
    data = read_file("inputs/example1.txt")
    # data = read_file("inputs/example2.txt")
    data = read_file("inputs/input.txt")

    # Part 1
    start_time = time.time()
    print("Part 1: " + str(solve_part1(data)))
    print("-> Part1 solved in: ", (time.time() - start_time))

    # Part 2
    start_time = time.time()
    print("Part 2: " + str(solve_part2(data)))
    print("-> Part2 solved in: ", (time.time() - start_time))

