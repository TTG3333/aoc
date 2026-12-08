import re


with open("Input.txt", "tr") as F:
    lines = F.read().splitlines()

requirements = {}
positions = {}
for line in lines:
    if match := re.match(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
        positions[match.group(1)] = (int(match.group(2)), int(match.group(3)))
    elif match := re.match(r"([A-Z]+) is ((?:\+|-)\d+),((?:\+|-)\d+) from ([A-Z]+)", line):
        requirements[match.group(1)] = (int(match.group(2)), int(match.group(3)), match.group(4))
    elif match := re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        requirements[match.group(1)] = (match.group(2), match.group(3))
    else:
        raise ValueError(f"Invalid line: {line}")

def check_location(loc):
    req = requirements[loc]
    if len(req) == 3:
        x, y, other = req
        if other not in positions:
            positions[other] = check_location(other)
        other_x, other_y = positions[other]
        return (other_x + x, other_y + y)
    elif len(req) == 2:
        other1, other2 = req
        if other1 not in positions:
            positions[other1] = check_location(other1)
        if other2 not in positions:
            positions[other2] = check_location(other2)
        x1, y1 = positions[other1]
        x2, y2 = positions[other2]
        return ((x1 + x2) // 2, (y1 + y2) // 2)
    else:
        raise ValueError(f"Invalid requirement for {loc}: {req}")

print(check_location("SHOVEL"))