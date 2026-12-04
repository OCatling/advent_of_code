from collections import Counter

from src import get_input_as_list


def part_1(input_data: list[int]):
    top_3 = Counter(input_data).most_common(3)
    multiplied = top_3[0][0] * top_3[1][0] * top_3[2][0]
    return multiplied

def part_2(input_data: list[int]):
    bottom_3 = Counter(input_data).most_common()[:-4:-1]
    multiplied = bottom_3[0][0] * bottom_3[1][0] * bottom_3[2][0]
    return multiplied

if __name__ == '__main__':
    data = get_input_as_list(year="2026", day="1", converter=int)
    data.sort()
    print(part_1(data))
    print(part_2(data))
