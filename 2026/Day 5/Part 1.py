with open("Input.txt", "tr") as F:
    buttons = [x.strip("[]") for x in F.read().split(" ")]

def parse_button(val, button):
    if button == "bksp":
        return val[:-1] if len(val) > 1 else "0"
    elif button == "oct":
        return oct(int(val))[2:]
    elif button.startswith("*"):
        return str(int(val) * int(button[1:]))
    elif button.startswith("/"):
        return str(int(val) // int(button[1:]))
    elif len(button.split("->")) == 2:
        return val.replace(button.split("->")[0], button.split("->")[1])
    else:
        return val + button

seen = set()
val = "0"
for b1 in buttons:
    val1 = parse_button(val, b1)
    seen.add(int(val1))
    for b2 in buttons:
        val2 = parse_button(val1, b2)
        seen.add(int(val2))
        for b3 in buttons:
            val3 = parse_button(val2, b3)
            seen.add(int(val3))
print(sum(seen))