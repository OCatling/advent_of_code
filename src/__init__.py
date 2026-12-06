import os
import requests

CACHE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache')
URL = 'https://adventofcode.com/'
SESSION_ID = "53616c7465645f5f9a37cbe62cf7d52773976488c7477adfc857f4148932e14b8acd7dbfd9113d96d67cd01fc129b5de22ed5047040db995ae90ed606a0fa0aa"


def get_input(year: str, day: str):
    cache_dir = os.path.join(CACHE_DIR, year)
    if not os.path.exists(cache_dir):
        os.makedirs(cache_dir)

    cached_input_path = os.path.join(cache_dir, f'input_day_{day}')
    if os.path.exists(cached_input_path):
        with open(cached_input_path, 'r') as in_file:
            return in_file.read().rstrip()

    url = f'{URL}{year}/day/{day}/input'
    resp = requests.get(url, cookies={'session': SESSION_ID})
    with open(cached_input_path, 'w') as out_file:
        out_file.write(resp.text)
        return resp.text.rstrip()


def iter_input(year: str, day: str, converter=str):
    input_data = get_input(year, day)
    input_as_list = input_data.split('\n')
    for i in input_as_list:
        try:
            yield converter(i)
        except:
            print(f"WARNING: Could Not Convert \"{i}\" to type {converter.__name__}")


def get_input_as_list(year: str, day: str, converter=str):
    return list(iter_input(year, day, converter))


def get_input_as_matrix(year: str, day: str):
    return [list(x) for x in get_input_as_list(year, day, str)]


def get_input_as_string(year: str, day: str):
    return "".join(get_input_as_list(year, day))
