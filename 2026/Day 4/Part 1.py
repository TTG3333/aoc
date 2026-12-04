with open("Input.txt", "tr") as F:
    barcodes = F.read().splitlines()

cost = 0
choices = "roygbv"
choices_length = len(choices)
for barcode in barcodes:
    colors = {char for char in barcode if char != "?"}
    if len(colors) == len(barcode):
        cost += len(barcode)
        continue
    if len(colors) <= 1:
        cost += 1
        continue
    needed = {pos:char for pos, char in enumerate(barcode) if char != "?"}
    for length in range(len(colors), len(barcode)):
        pick = [needed[pos] if pos in needed else None for pos in range(length)]
        for i, char in enumerate(pick):
            if char is None:
                continue
            for pos, req in needed.items():
                if pos % length == i and req != char:
                    break
            else:
                continue
            break
        else:
            num_to_try = choices_length ** pick.count(None)
            for i in range(num_to_try):
                temp = pick.copy()
                for pos in range(length):
                    if temp[pos] is None:
                        choice = choices[i % choices_length]
                        i //= choices_length
                        for p, r in needed.items():
                            if p % length == pos and r != choice:
                                break
                        else:
                            continue
                        break
                else:
                    cost += length
                    break
            else:
                continue
            break
    else:
        cost += len(barcode)
print(cost)