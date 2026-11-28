list1 = [10, 20, 30, 50, 10, 100]

"""
To check if the number exists in the list we use hash set
because hash set allows to check quickly and reducing time
complexity because set uses hash to find the value and set has 
O(1) timecomplexity whereas using only list has O(n)"""

convset = set(list1)

target = int(input("Enter Target: "))


if target in convset:
    print(f"Target: {target}, found in List")
else:
    print("Target not found")