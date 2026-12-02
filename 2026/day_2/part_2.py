import os

dir_path = os.path.dirname(os.path.realpath(__file__))

d = dict()
with open(f"{dir_path}/input.txt", "r") as file:
    prog = file.readline().strip()

wp = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

current = 0
n = len(wp)
total = 0

instructions = {}
for c in prog:
    if c in instructions:
        instructions[c] += 1
    else:
        instructions[c] = 1

inst = "r"
visited = set()
while len(visited) < len(instructions):
    mv = 0
    for k in instructions:
        if k not in visited:
            for i in range(1, n + 1):
                s = (current + i) % n
                if wp[s] == k:
                    if i > mv:
                        mv = i
                        inst = k
                    break
    visited.add(inst)
    a = (instructions[inst] - 1) * 6
    step = mv + a
    total += step
    current = (current + step) % n


print(total)
