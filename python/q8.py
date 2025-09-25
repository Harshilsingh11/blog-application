
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

merged_both_dict = {}


for key, value in dict1.items():
    merged_both_dict[key] = value

for key, value in dict2.items():
    merged_both_dict[key] = value

print(merged_both_dict)
