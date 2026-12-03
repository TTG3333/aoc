with open("Input.txt", "tr") as F:
    line = F.read()

letters = "roygbv"

def get_distance(pos, letter):
    pos_index = pos % 6
    letter_index = letters.find(letter)
    if letter_index == pos_index:
        return 6
    elif letter_index < pos_index:
        return 6 - (pos_index - letter_index)
    else:
        return letter_index - pos_index


remaining = {l:line.count(l) for l in letters if line.count(l) > 0}
travel = 0
while sum(remaining.values()) > 0:
    letter = max(remaining.keys(), key=lambda l: get_distance(travel, l))
    distance = get_distance(travel, letter)
    travel += distance
    if remaining[letter] == 1:
        del remaining[letter]
    else:
        remaining[letter] -= 1
print(travel)