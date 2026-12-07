from itertools import combinations
from pathlib import Path


def is_square(first, second, coords):
    row0, col0 = first
    row1, col1 = second
    side = abs(row1 - row0)
    return (
        side > 0
        and side == abs(col1 - col0)
        and (row0, col1) in coords
        and (row1, col0) in coords
    )


def is_square_any_rotation(first, second, coords):
    row0, col0 = first
    row1, col1 = second
    dr, dc = row1 - row0, col1 - col0
    row_sum, col_sum = row0 + row1, col0 + col1

    # Rotate the diagonal 90 degrees around its midpoint. Keep the
    # coordinates doubled until we know the new corners are on the grid.
    row2, col2 = row_sum - dc, col_sum + dr
    row3, col3 = row_sum + dc, col_sum - dr
    if row2 % 2 or col2 % 2:
        return False
    return (row2 // 2, col2 // 2) in coords and (row3 // 2, col3 // 2) in coords


def count_squares(arr, check_square):
    coords = set()
    for row, cells in enumerate(arr):
        for col, cell in enumerate(cells):
            if cell == '#':
                coords.add((row, col))

    num_squares = 0
    for first, second in combinations(coords, 2):
        if check_square(first, second, coords):
            num_squares += 1

    # Each square is found twice, once for each diagonal.
    return num_squares // 2


def part_one(arr):
    return count_squares(arr, is_square)


def part_two(arr):
    return count_squares(arr, is_square_any_rotation)


with Path(__file__).with_name('input.txt').open() as f:
    arr = [list(line.rstrip('\n')) for line in f]

if __name__ == '__main__':
    print(part_one(arr))
    print(part_two(arr))
