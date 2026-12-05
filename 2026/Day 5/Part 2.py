from queue import Queue


with open("Input.txt", "tr") as F:
    buttons = [x.strip("[]") for x in F.read().split(" ")]

def digit_safety(func):
    def wrapper(val, button):
        new_val = func(val, button)
        if len(new_val) > 4:
            return val
        return new_val
    return wrapper

@digit_safety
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
to_check = Queue()
to_check.put("0")
while to_check.qsize() != 0:
    val = to_check.get()
    try:
        if int(val) in seen:
            continue
        seen.add(int(val))
        for b in buttons:
            new_val = parse_button(val, b)
            if new_val != val:
                to_check.put(new_val)
    finally:
        to_check.task_done()

print(sum(seen))