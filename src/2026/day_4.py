from src import get_input_as_list


def part_1(input_data):
    def is_valid(barcode, length) -> bool:
        pattern = {}

        for i, char in enumerate(barcode):
            if char == "?":
                continue
            position = i % length
            if position in pattern:
                if pattern[position] != char:
                    return False
            else:
                pattern[position] = char
        return True


    results = []
    for barcode in input_data:
        for i in range(1, len(barcode) + 1):
            barcode_result = is_valid(barcode, i)
            if barcode_result:
                results.append(i)
                break
    return sum(results)


def part_2(input_data: list[str]):
    barcode = ["".join(input_data)]
    result = part_1(barcode)
    return result


if __name__ == '__main__':
    input = get_input_as_list("2026", "4")
    part_1_result = part_1(input)
    print(part_1_result)
    part_2_result = part_2(input)
    print(part_2_result)
