def Duplicates_value(arr):
    freq = {}
    duplicates = []

    for i in arr:
        if i in freq:
            freq[i] += 1
        else:
            freq[i] = 1

    for i, count in freq.items():
        if count > 1:
            duplicates.append(i)

    return duplicates


arr = [1, 2, 3, 2, 4, 5, 1, 6]
print("The duplicate value are:",Duplicates_value(arr))  
