list = [10, 20, 30, 40, 100, 1000]

largest = list[0]

for i in list:
    if i>largest:
        largest = i
print("Largest: ", largest)