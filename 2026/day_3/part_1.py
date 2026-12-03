import os

dir_path = os.path.dirname(os.path.realpath(__file__))

data = set()
with open(f"{dir_path}/input.txt", "r") as file:
    lines = file.readlines()
    for y in range(len(lines)):
        for x in range(len(lines[y])):
            c = lines[y][x]
            if c == "#":
                data.add((x, y))


def find_squares(item, d):
    found = set()
    x1, y1 = item
    for item2 in d:
        if item2 != item:
            x2, y2 = item2
            if x2 == x1:
                side = abs(y2 - y1)
                item3 = (x1 + side, y1)
                item4 = (x2 + side, y2)
                if item3 in d and item4 in d:
                    found.add(tuple(sorted([item, item2, item3, item4])))
    return found


total = set()
for point in data:
    total.update(find_squares(point, data))

print(len(total))
