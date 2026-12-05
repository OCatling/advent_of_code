from itertools import combinations
from typing import Any

from src import get_input_as_matrix


def part_1(input_data):
    coords = get_coordinates(input_data)

    count = 0
    for (x1, y1), (x2, y2) in combinations(coords, 2):
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)

        if dx == 0 or dx != dy:
            continue

        if (x1, y2) in coords and (x2, y1) in coords:
            count += 1

    # Each square has two diagonals
    return count // 2


def part_2(input_data):
    coords = get_coordinates(input_data)

    count = 0
    for (x1, y1), (x2, y2) in combinations(coords, 2):

        # Find the center
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2

        # Distance from center to endpoint
        dx = (x2 - x1) / 2
        dy = (y2 - y1) / 2

        # Rotate 90 degrees to find other corners
        c = (cx - dy, cy + dx)
        d = (cx + dy, cy - dx)

        # Check whether both corners exist
        if c in coords and d in coords:
            count += 1

    # Each square has two diagonals
    return count // 2


def get_coordinates(matrix: list[list[str]]) -> set[tuple[int, int]]:
    coordinates = []
    for r_index, row in enumerate(matrix):
        for c_index, col in enumerate(row):
            if col == "#":
                coordinates.append((r_index, c_index))
    return set(coordinates)


if __name__ == "__main__":
    input_data = [["#",".","#"],[".",".","."],["#",".","#"]]
    input_data = get_input_as_matrix("2026", "3")
    part_1_result = part_1(input_data)
    print(f"Part 1: {part_1_result}")
    part_2_result = part_2(input_data)
    print(f"Part 2: {part_2_result}")
