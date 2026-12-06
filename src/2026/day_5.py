from src import get_input_as_string


def part_1(input_data):
    symbols = input_data.replace("[", "").replace("]", "").split(" ")
    symbol_table = parse_symbols_into_table(symbols)

    result = loop_and_execute_symbol_table(symbol_table, 3)
    return sum(result)


def part_2(input_data):
    symbols = input_data.replace("[", "").replace("]", "").split(" ")
    symbol_table = parse_symbols_into_table(symbols)

    result = loop_and_execute_symbol_table(symbol_table)
    return sum(result)

def loop_and_execute_symbol_table(symbol_table: dict, number_of_button_presses: int=None):
    visited = {0}
    current_values = {0}

    presses = 0

    while current_values:
        if number_of_button_presses is not None:
            if presses >= number_of_button_presses:
                break

        next_values = set()
        for value in current_values:
            for operation, operands in symbol_table.items():
                for operand in operands:
                    result = execute(value, operation, operand)
                    if result not in visited:
                        if result > 9999:
                            continue
                        next_values.add(result)
                        visited.add(result)
        current_values = next_values
        presses += 1
    return visited


def execute(value, operation, operand):
    if operation == "multiply":
        return value * operand
    elif operation == "divide":
        return value // operand
    elif operation == "bksp":
        return int(str(value)[:-1] or 0)
    elif operation == "oct":
        return  int(format(value, "o"))
    elif operation == "replace":
        return int(str(value).replace(str(operand[0]), str(operand[1])))
    elif operation == "append":
        return int(str(value) + str(operand))
    else:
        raise ValueError("Unknown Operation")


def parse_symbols_into_table(symbols: list[str]):
    symbol_table = {
        "append": [],
        "multiply": [],
        "divide": [],
        "bksp": [],
        "replace": [],
        "oct": [],
    }
    for symbol in symbols:
        if symbol == "bksp":
            symbol_table["bksp"].append("bksp")
            continue
        elif symbol == "oct":
            symbol_table["oct"].append("oct")
            continue
        elif symbol.startswith("*"):
            symbol_table["multiply"].append(int(symbol[1:]))
            continue
        elif symbol.startswith("/"):
            symbol_table["divide"].append(int(symbol[1:]))
            continue
        elif symbol.isdigit():
            symbol_table["append"].append(symbol)
            continue
        elif len(symbol) == 4 and symbol[1:3] == "->":
            symbol_table["replace"].append((symbol[0], symbol[3]))
            continue
        else:
            raise ValueError("Unknown Symbol")
    return symbol_table


if __name__ == "__main__":
    input_data = get_input_as_string("2026", "5")
    part_1_result = part_1(input_data)
    print(part_1_result)
    part_2_result = part_2(input_data)
    print(part_2_result)