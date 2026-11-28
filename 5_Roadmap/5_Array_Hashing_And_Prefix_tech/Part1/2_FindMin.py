
list = [10, 2, 30, 35, 40, 50, 100]

smallest = list[0]

for i in list:
    if i < smallest:
        smallest = i
print("Minimum: ", smallest)