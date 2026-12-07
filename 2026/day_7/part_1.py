import os
import re

dir_path = os.path.dirname(os.path.realpath(__file__))

pattern_1 = r"(\w+)( is at )(.?\d+,.?\d+)"
pattern_2 = r"(\w+)( is )(.?\d+,.?\d+)( from )(\w+)"
pattern_3 = r"(\w+)( is between )(\w+)( and )(\w+)"

known = {}
unknown_from = {}
unknown_between = {}
target = "SHOVEL"


def calc_from(nu: str, nk: str, coordinates: tuple):
    x, y = coordinates
    x1, y1 = known[nk]
    known[nu] = x1 + x, y1 + y


def calc_between(nu: str, nk1: str, nk2: str):
    x1, y1 = known[nk1]
    x2, y2 = known[nk2]
    x = (x1 + x2) // 2
    y = (y1 + y2) // 2
    known[nu] = (x, y)


with open(f"{dir_path}/input.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        if target in line:
            print(line)
        match_1 = re.match(pattern=pattern_1, string=line)
        if match_1:
            node = match_1.group(1)
            x, y = match_1.group(3).split(",")
            coords = (int(x), int(y))
            known[node] = coords
        match_2 = re.match(pattern=pattern_2, string=line)
        if match_2:
            node = match_2.group(1)
            x, y = match_2.group(3).split(",")
            coords = (int(x), int(y))
            from_node = match_2.group(5)
            if from_node in known:
                calc_from(nu=node, nk=from_node, coordinates=coords)
            else:
                unknown_from[node] = [coords, from_node]
        match_3 = re.match(pattern=pattern_3, string=line)
        if match_3:
            node = match_3.group(1)
            node_1 = match_3.group(3)
            node_2 = match_3.group(5)
            if node_1 in known and node_2 in known:
                calc_between(nu=node, nk1=node_1, nk2=node_2)
            else:
                unknown_between[node] = (node_1, node_2)


def add_to_known(n: str):
    while n not in known:
        if n in unknown_from:
            coords, cn = unknown_from[n]
            if cn in known:
                calc_from(nu=n, nk=cn, coordinates=coords)
                unknown_from.pop(n)
            else:
                add_to_known(cn)
        elif n in unknown_between:
            n1, n2 = unknown_between[n]
            if n1 in known and n2 in known:
                calc_between(nu=n, nk1=n1, nk2=n2)
                unknown_between.pop(n)
            else:
                if n1 not in known:
                    add_to_known(n1)
                if n2 not in known:
                    add_to_known(n2)
        else:
            continue


add_to_known(target)
print(known[target])
