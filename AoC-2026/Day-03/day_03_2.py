from pprint import pprint

from Inputs.AoC_2026.input_03 import input_data


# input_data = """#...#
# .....
# .....
# .....
# #...#"""
#
# input_data = """.#...
# ....#
# .....
# #....
# ...#."""
#
# input_data = """..#..
# .....
# #...#
# .....
# ..#.."""
#
# input_data = """#..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#"""
#
# input_data = """..#....
# ....#..
# .#....#
# ...#...
# #....#.
# ..#....
# ....#.."""
#
# input_data = """#.###
# .##.#
# ##.##
# .#.#.
# .##.#"""
#
# input_data = """#######
# #######
# #######
# #######
# #######
# #######
# #######"""


plot_area: list[str] = input_data.splitlines()

num_rows = len(plot_area)
num_cols = len(plot_area[0])

def find_squares(start_row: int, start_col: int) -> int:
    current_row = start_row
    current_col = start_col
    result = 0
    while True:
        current_row += 1
        current_col += 1
        if current_row == num_rows or current_col == num_cols:
            return result

        result += check_rotated_squares(start_row, start_col, current_row, current_col)


def check_rotated_squares(top: int, left: int, bottom: int, right: int) -> int:
    result = 0
    p1_row = top
    p1_col = left
    p2_row = top
    p2_col = right
    p3_row = bottom
    p3_col = left
    p4_row = bottom
    p4_col = right

    for shift_val in range(bottom - top):
        if plot_area[p1_row][p1_col] == "#" and \
            plot_area[p2_row][p2_col] == "#" and \
            plot_area[p3_row][p3_col] == "#" and \
                plot_area[p4_row][p4_col] == "#":
            result += 1

        p1_col += 1
        p2_row += 1
        p3_row -= 1
        p4_col -= 1

    return result


num_squares = 0
for r in range(num_rows-1):
    for c in range(num_cols-1):
        num_squares += find_squares(r, c)

pprint(num_squares)
