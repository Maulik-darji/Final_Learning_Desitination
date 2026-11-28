list1 = [10, 20, 30, 50, 100, 90]

largest = float('-inf')
seclargest = float('-inf')

for i in list1:
    if i> largest:
        seclargest = largest
        largest = i
    elif i>seclargest  and i != largest:
        seclargest = i

print("Second Largest: ", seclargest)