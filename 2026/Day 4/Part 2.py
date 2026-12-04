with open("Input.txt", "tr") as F:
    barcode = "".join(F.read().splitlines())

cost = 0
choices = "roygbv"
choices_length = len(choices)
colors = {char for char in barcode if char != "?"}
needed = {pos:char for pos, char in enumerate(barcode) if char != "?"}
for length in range(len(colors), len(barcode)):
    constraints = [None for _ in range(length)]
    for pos, char in needed.items():
        if constraints[pos % length] is None:
            constraints[pos % length] = char
        elif constraints[pos % length] != char:
            break
    else:
        cost = length
        break
else:
    cost += len(barcode)
print(cost)