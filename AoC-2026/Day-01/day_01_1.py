from Inputs.AoC_2026.input_01 import input_data


example_input_data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

result_dict = {}
for one_line in input_data.split():
    val = int(one_line)
    result_dict[val] = result_dict.get(val, 0) + 1

result_list = [
    (v, c)
    for v, c in result_dict.items()
]
result_list.sort(key=lambda x: x[1], reverse=True)
print(result_list[0][0] * result_list[1][0] * result_list[2][0])
