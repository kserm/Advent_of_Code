import os

dir_path = os.path.dirname(os.path.realpath(__file__))

ops = []
with open(f"{dir_path}/input.txt", "r") as file:
    line = file.readline()
    ops = [i.strip("[]") for i in line.strip().split()]

start = 0

def perform_op(current: int, op: str):
    if "*" in op:
        m = op.strip("*")
        current *= int(m)
    elif "/" in op:
        d = op.strip("/")
        current = current // int(d)
    elif op == "bksp":
        if current < 10:
            current = 0
        else:
            current = int(str(current)[:-1])
    elif op == "oct":
        current = int(oct(current)[2:])
    elif "->" in op:
        a, b = (i for i in op.split("->"))
        t = str(current)
        current = int(t.replace(a, b))
    else:
        current = int(str(current)+op)
    return current

nums = {0}
to_check = {0}

while to_check:
    new_set = set()
    for n in to_check:
        for op in ops:
            current = perform_op(n, op)
            if current > 9999:
                continue
            if current not in nums:
                nums.add(current)
                new_set.add(current)
    to_check = new_set

print(sum(nums))