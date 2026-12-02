from Inputs.AoC_2026.input_02 import input_data
from pprint import pprint


# input_data = "obbvb"
# input_data = "roygbv"
# input_data = "vbgyor"
# input_data = "vvvvvv"


d2 = {
    c1 : {
        c2: d
        for c2, d in zip("roygbvroygbv"[i:], range(1, 7))
    }
    for c1, i in zip("roygbv", range(1,7))
}
pprint(d2)

position = 0
current_color = "r"
for next_color in input_data:
    position += d2[current_color][next_color]
    current_color = next_color

print(position)
