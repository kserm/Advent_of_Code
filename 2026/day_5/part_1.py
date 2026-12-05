import os
import itertools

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

nums = set()
combs = [
    combo
    for r in range(1, 4)
    for combo in itertools.product(ops, repeat=r)
]
for comb in combs:
    c = 0
    for o in comb:
        c = perform_op(c, o)
    nums.add(c)
    # break

print(sum(nums))