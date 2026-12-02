import os

dir_path = os.path.dirname(os.path.realpath(__file__))

d = dict()
with open(f"{dir_path}/input.txt", "r") as file:
    prog = file.readline()

wp = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


current = 0
n = len(wp)
total = 0
for c in prog:
    for i in range(1, n + 1):
        indx = (current + i) % n
        if wp[indx] == c:
            total += i
            current = indx
            break

print(total)
