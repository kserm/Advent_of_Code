import os

dir_path = os.path.dirname(os.path.realpath(__file__))

seed = ""
pass_start = 0
pass_len = 0

data: dict[str, set] = {}
with open(f"{dir_path}/input.txt", "r") as file:
    lines = file.readlines()
    seed = lines[0].strip().split()[1]
    pass_start = int(lines[1].strip().split()[2])
    pass_len = int(lines[2].strip().split()[2])

min_len = pass_start + pass_len
counter = 0
while len(seed) < min_len:
    a = counter
    if a == 0:
        b = 1
    else:
        b = 2 * counter + 1
    subst = seed[a:b]
    seed = seed + subst[::-1]
    counter += 1

pass_res = seed[pass_start - 1 : pass_start + pass_len - 1]
print(pass_res)
print(len(pass_res))
