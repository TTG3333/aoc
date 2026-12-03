with open("Input.txt", "tr") as F:
    grid = F.read().splitlines()

def check_square(row, col, offset):
    if not (row + offset < len(grid) and grid[row + offset][col] == "#"):
        return False
    if not (col + offset < len(grid[row]) and grid[row][col + offset] == "#"):
        return False
    if not grid[row + offset][col + offset] == "#":
        return False
    return True

count = 0
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == "#":
            for offset in range(1, len(grid[row]) - col):
                if check_square(row, col, offset):
                    count += 1
print(count)