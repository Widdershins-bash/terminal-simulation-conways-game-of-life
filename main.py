from pprint import pprint
import random
import time
import os

symbols = "□, 🔲, ⬜, ◻, ‾, _"


def dead_state(width: int, height: int) -> list[list]:
    board: list[list] = [[0 for _ in range(width)] for _ in range(height)]

    return board


def random_state(width: int, height: int) -> list[list]:
    state: list[list] = dead_state(width, height)

    for i, row in enumerate(state):
        for j, value in enumerate(row):
            state[i][j] = random.randint(0, 1)

    return state


def render(board: list[list]) -> None:
    ceiling: str = " " + "__" * len(board[0])
    floor: str = " " + "‾‾" * len(board[0]) + "\n"

    layers: list[str] = []
    for i, row in enumerate(board):
        layer: str = ""
        for j, value in enumerate(row):
            if value == 1:
                layer += "⬜"
            else:
                layer += "  "
        layers.append(layer)

    # print(ceiling)
    # [print("|" + layer + "|") for layer in layers]
    [print(layer) for layer in layers]
    # print(floor)


def next_board_state(board: list[list]) -> list[list]:

    state: list[list] = board

    def get_valid_coordinates(board: list[list]) -> dict[tuple, int]:
        valid_c: dict[tuple, int] = {(i, j): value for i, row in enumerate(board) for j, value in enumerate(row)}
        return valid_c

    def get_neighbors(valid_coordinates: dict[tuple, int], coordinate: tuple) -> dict[tuple, int]:
        rules: dict = {0: (-1, -1), 1: (-1, 0), 2: (-1, 1), 3: (0, -1), 4: (0, 1), 5: (1, -1), 6: (1, 0), 7: (1, 1)}
        neighbors: dict[tuple, int] = {}
        c: tuple = coordinate
        valid_c = valid_coordinates

        for i in range(8):
            rule = rules[i]
            neighbor: tuple = (c[0] + rule[0], c[1] + rule[1])
            if neighbor in valid_c.keys():
                neighbors[neighbor] = valid_c[neighbor]

        return neighbors

    def switch_coordinate_state(value: int, neighbors: dict[tuple, int]) -> int:
        dead_cells: int = 0
        live_cells: int = 0

        for value_ in neighbors.values():
            if value_ == 0:
                dead_cells += 1
            elif value_ == 1:
                live_cells += 1

        if value == 1 and live_cells <= 1:
            value = 0
        elif value == 1 and 2 <= live_cells <= 3:
            value = 1
        elif value == 1 and live_cells > 3:
            value = 0
        elif value == 0 and live_cells == 3:
            value = 1

        return value

    valid_c = get_valid_coordinates(board)

    for coordinate, value in valid_c.items():
        neighbors = get_neighbors(valid_c, coordinate)
        state[coordinate[0]][coordinate[1]] = switch_coordinate_state(value, neighbors)

    return state


if __name__ == "__main__":
    board_initializer = random_state(100, 40)
    render(board_initializer)
    previous_state = board_initializer

    while True:
        os.system("cls")
        next_board = next_board_state(previous_state)
        render(next_board)
        previous_state = next_board

        time.sleep(0.1)
