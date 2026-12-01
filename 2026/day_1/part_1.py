import os

dir_path = os.path.dirname(os.path.realpath(__file__))

d = dict()
with open(f"{dir_path}/input.txt", "r") as file:
    for line in file.readlines():
        num = int(line.strip())
        if num in d.keys():
            d[num] += 1
        else:
            d[num] = 1

target_dict = {k: v for k, v in sorted(d.items(), key=lambda item: item[1])[-3:]}

result = 1
for k in target_dict.keys():
    result *= k

print(result)
