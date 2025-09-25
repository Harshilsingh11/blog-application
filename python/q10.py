data = [0, 3, 12, 0, 4, 9, 0,]

result = []

for i in data:
    if i != 0:
        result.append(i)


count_zeros = data.count(0)
for _ in range(count_zeros):
    result.append(0)

print(result)
