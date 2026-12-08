import re


with open("Input.txt", "tr") as F:
    lines = F.read().splitlines()

seen_vars = {}
var_counter = 0
equations = []

def get_id(var):
    global var_counter
    if var not in seen_vars:
        seen_vars[var] = var_counter
        var_counter += 1
    return seen_vars[var]

for line in lines:
    if match := re.match(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
        equations.append(("equals", get_id(match.group(1)), complex(int(match.group(2)), int(match.group(3)))))
    elif match := re.match(r"([A-Z]+) is ((?:\+|-)\d+),((?:\+|-)\d+) from ([A-Z]+)", line):
        equations.append(("offset", get_id(match.group(1)), complex(int(match.group(2)), int(match.group(3))), get_id(match.group(4))))
    elif match := re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        equations.append(("between", get_id(match.group(1)), get_id(match.group(2)), get_id(match.group(3))))
    else:
        raise ValueError(f"Invalid line: {line}")

M = []
for eq in equations:
    row = [0] * var_counter
    match eq[0]:
        case "equals":
            row[eq[1]] = 1
            row.append(eq[2])
            M.append(row)
        case "offset":
            row[eq[1]] = 1
            row[eq[3]] = -1
            row.append(eq[2])
            M.append(row)
        case "between":
            row[eq[1]] = 2
            row[eq[2]] = -1
            row[eq[3]] = -1
            row.append(0)
            M.append(row)

m, n = len(M), len(M[0])
row = 0
for col in range(n - 1):
    if row >= m:
        break
    pivot = next((r for r in range(row, m) if M[r][col] != 0), None)
    if pivot is None:
        continue
    M[row], M[pivot] = M[pivot], M[row]
    if M[row][col] != 1:
        M[row] = [x / M[row][col] for x in M[row]]
    for r in range(m):
        if r == row:
            continue
        if M[r][col] != 0:
            M[r] = [M[r][c] - M[row][c] * M[r][col] for c in range(n)]
    row += 1

for row in M:
    if all(x == 0 for i, x in enumerate(row[:-1]) if i != get_id("X")) and row[get_id("X")] == 1:
        print(f"{row[-1].real:.0f},{row[-1].imag:.0f}")