with open("Input.txt", "tr") as F:
    line = F.read()

letters = "roygbv"
pos = 0
for letter in line:
    pos_index = pos % 6
    letter_index = letters.find(letter)
    if letter_index == pos_index:
        pos += 6
    elif letter_index < pos_index:
        pos += 6 - (pos_index - letter_index)
    else:
        pos += letter_index - pos_index
print(pos)