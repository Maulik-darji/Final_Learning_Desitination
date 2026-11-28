list = [10, 20, 30, 10, 20, 10, 10, 10, 50, 10]
count = 0


target = int(input("Enter Number to count: "))

for i in list:
    if i == target:
        count += 1
print(f"{target} appears :", count, "times")