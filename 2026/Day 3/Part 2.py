import math

with open("Input.txt", "tr") as F:
    grid = F.read().splitlines()

class OutOfBoundsException(Exception):
    pass


def reduce_fraction(num, denom):
    if num == 0:
        return (0, 1)
    if denom == 0:
        raise ZeroDivisionError("Denominator cannot be zero.")
    gcd = math.gcd(num, denom)
    return (num // gcd, denom // gcd)

max_offset = min(len(grid), len(grid[0])) - 1
offsets = set((
    reduce_fraction(-col_offset, row_offset) for col_offset in range(max_offset + 1) for row_offset in range(1, max_offset + 1)
))

def check_square(row, col, col_offset, row_offset, multiplier=1):
    """The row/col represent the top-left corner, and the offset*multiplier is to travel to the bottom-left corner"""
    row_offset *= multiplier
    col_offset *= multiplier
    points = [
        (row+row_offset, col+col_offset),  # Bottom-left
        (row-col_offset, col+row_offset),  # Top-right
        (row+row_offset-col_offset, col+col_offset+row_offset)  # Bottom-right
    ]
    for nr, nc in points:
        if not (0 <= nr < len(grid) and 0 <= nc < len(grid[nr])):
            raise OutOfBoundsException("Square exceeds grid boundaries.")
        if grid[nr][nc] != "#":
            return False
    return True

count = 0
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == "#":
            for co, ro in offsets:
                for multiplier in range(1, max_offset + 1):
                    try:
                        if check_square(row, col, co, ro, multiplier):
                            count += 1
                    except OutOfBoundsException:
                        break
print(count)
