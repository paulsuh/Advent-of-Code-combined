from Inputs.AoC_2026.input_02 import input_data
from pprint import pprint


# input_data = "rybryb"
# input_data = "vrvbvg"
# input_data = "groovyyoyo"
# input_data = "roygbvroygbvroygbv"


d2 = {
    c1 : {
        c2: d
        for c2, d in zip("roygbvroygbv"[i:], range(1, 7))
    }
    for c1, i in zip("roygbv", range(1,7))
}
pprint(d2)

counts_dict = {}
for one_color in input_data:
    counts_dict[one_color] = counts_dict.get(one_color, 0) + 1
counts_dict["r"] += 1
pprint(counts_dict)

next_color_dict = {
    c: max([
        (v, k)
        for k, v in d2[c].items()
        if k != c and k in counts_dict
    ])
    for c in counts_dict.keys()
}
pprint(next_color_dict)

current_color = "r"
current_position = 0
while True:
    current_position += (counts_dict[current_color] - 1) * 6
    del counts_dict[current_color]
    if len(counts_dict) == 0:
        break
    next_move, next_col = next_color_dict[current_color]
    current_position += next_move
    current_color = next_col

print(current_position)
