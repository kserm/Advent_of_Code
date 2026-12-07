import os

dir_path = os.path.dirname(os.path.realpath(__file__))

data: dict[str, set] = {}
with open(f"{dir_path}/input.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        ls, rs = line.strip().split("-")
        rs_ids = rs.split(",")
        if ls not in data:
            data[ls] = set(rs_ids)
        if ls in data:
            data[ls].update(rs_ids)
        for i in rs_ids:
            if i not in data:
                data[i] = {ls}
            if i in data:
                data[i].add(ls)

while len(data) > 1:
    to_delete = set()
    for k, v in data.items():
        if len(v) != 4:
            to_delete.add(k)
    for id in to_delete:
        data.pop(id)
    for item in data:
        data[item].difference_update(to_delete)

print(data)
