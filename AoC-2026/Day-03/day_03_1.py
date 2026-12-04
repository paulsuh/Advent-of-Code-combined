from pprint import pprint

from Inputs.AoC_2026.input_03 import input_data


# input_data = """#...#
# .....
# .....
# .....
# #...#"""
#
# input_data = """.#..#
# .....
# .....
# .#..#
# ....."""
#
# input_data = """.....
# .....
# .##..
# .##..
# ....."""
#
# input_data = """#.###
# .##.#
# ##.##
# .#.#.
# .##.#"""
#
# input_data = """#..#
# .##.
# .##.
# #..#"""
#
# input_data = """#...#..
# .......
# ..#...#
# .......
# #...#..
# .......
# ..#...#"""
#
# input_data = """.##..
# .##.#
# .....
# #.##.
# ..##."""
#
# input_data = """#.#.#
# .....
# #.#.#
# .....
# #.#.#"""
#
# input_data = """#####
# #####
# #####
# #####
# #####"""

plot_area: list[str] = input_data.splitlines()

num_rows = len(plot_area)
num_cols = len(plot_area[0])

def find_squares_one_direction(start_row: int, start_col: int, row_step: int, col_step: int) -> set[tuple[int, int, int, int]]:
    current_row = start_row
    current_col = start_col
    result = set()
    while True:
        current_row += row_step
        current_col += col_step
        if current_row < 0 or current_row == num_rows or \
            current_col < 0 or current_col == num_cols:
            return result

        if plot_area[start_row][current_col] == "#" and \
            plot_area[current_row][start_col] == "#" and \
            plot_area[current_row][current_col] == "#":
            result.add(
                (
                    min(start_row, current_row),
                    min(start_col, current_col),
                    max(start_row, current_row),
                    max(start_col, current_col),
                )
            )


def find_squares(start_row: int, start_col: int) -> set[tuple[int, int, int, int]]:
    result = set()
    result |= find_squares_one_direction(start_row, start_col, 1, 1)
    result |= find_squares_one_direction(start_row, start_col, -1, 1)
    result |= find_squares_one_direction(start_row, start_col, 1, -1)
    result |= find_squares_one_direction(start_row, start_col, -1, -1)

    return result

# pprint(plot_area)

all_squares = set()
for r in range(num_rows):
    for c in range(num_cols):
        if plot_area[r][c] == "#":
            all_squares |= find_squares(r, c)

pprint(all_squares)
print(len(all_squares))
