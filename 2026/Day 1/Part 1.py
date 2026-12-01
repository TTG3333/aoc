with open("Input.txt", "tr") as F:
    lines = F.read().splitlines()

ids = {}
for line in lines:
    if line not in ids:
        ids[line] = 1
    else:
        ids[line] += 1
top3 = sorted(ids.items(), key=lambda x: x[1], reverse=True)[:3]

result = 1
for i in top3:
    result *= int(i[0])
print(result)