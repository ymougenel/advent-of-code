#!/usr/bin/env python3
import time
import re


def read_file(file_name):
    with open(file_name) as input_file:
        return [line for line in input_file.read().splitlines()]


def parse_line(line):
    return re.compile(r'\d+').findall(line)


def solve_part1(map):
    square_count = []
    N = len(map)
    for i in range(N):
        for j1 in range(N):
            if map[i][j1] == "#":
                for j2 in range(j1 + 1, N):
                    if map[i][j2] == "#" and i + j2 - j1 < N and map[i + j2 - j1][j1] == "#" and map[i + j2 - j1][
                        j2] == "#":
                        square_count.append([(i, j1), (i, j2), (i + j2 - j1, j1), (i + j2 - j1, j2)])
    return len(square_count)


def solve_part2(map):
    square_positions = []
    N = len(map)
    trees_positions = []
    for i in range(N):
        for j in range(N):
            if map[i][j] == "#":
                trees_positions.append((i, j))

    for k1 in range(len(trees_positions)):
        Ai, Aj = trees_positions[k1]
        for k2 in range(k1 + 1, len(trees_positions)):
            Bi, Bj = trees_positions[k2]
            # Avoid solution duplication: force B tree on the right and bottom area from A tree
            if Bj > Aj and Bi >= Ai:
                # Calculate translation vector (u,v)=B-A
                u, v = (Bi - Ai, Bj - Aj)

                # Applies rotation twice for C and D
                Ci, Cj = (Bi + v, Bj - u)
                Di, Dj = (Ci - u, Cj - v)
                # Check if new rotated points C/D match trees
                if 0 <= Ci < N and 0 <= Cj < N and 0 <= Di < N and 0 <= Dj < N and map[Ci][Cj] == "#" and map[Di][
                    Dj] == "#":
                    square_positions.append(((Ai, Aj), (Bi, Bj), (Ci, Cj), (Di, Dj)))
    return len(square_positions)


if __name__ == '__main__':
    # Parse input file
    data = read_file("inputs/example1.txt")
    data = read_file("inputs/example2.txt")
    data = read_file("inputs/example3.txt")
    data = read_file("inputs/input.txt")

    # Part 1
    start_time = time.time()
    print("Part 1: " + str(solve_part1(data)))
    print("-> Part1 solved in: ", (time.time() - start_time))

    # Part 2
    start_time = time.time()
    print("Part 2: " + str(solve_part2(data)))
    print("-> Part2 solved in: ", (time.time() - start_time))
