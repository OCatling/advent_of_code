from collections import Counter

from src import get_input


def part_1(input_data):
    letters = "roygbv"
    current = 0
    total = 0

    for char in input_data:
        target = letters.index(char)
        distance = (target - current) % 6

        if distance == 0:
            distance = 6

        total += distance
        current = target

    return total


def part_2(input_data: str):

    ORDER = "roygbv"

    def distance(a, b):
        return (ORDER.index(b) - ORDER.index(a)) % 6 or 6

    def longest_route(sequence):
        counts = Counter(sequence.lower())

        route = "".join(c * counts[c] for c in "rvbgyo")

        current = "r"
        total = 0

        for char in route:
            total += distance(current, char)
            current = char

        return total

    route, total = longest_route(input_data)

    print(f"Maximum distance: {total}")

    return total



if __name__ == "__main__":
    input_data = get_input("2026", "2")
    print(part_1(input_data))
    print(part_2(input_data))